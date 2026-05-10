"""GitHub API client для получения данных о репозиториях."""
import re
import requests
from typing import Dict, Optional, List, Any


class GitHubClient:
    """Клиент для работы с GitHub API."""
    
    BASE_URL = "https://api.github.com"
    
    def __init__(self, token: Optional[str] = None):
        self.token = token
        self.headers = {}
        if token:
            self.headers["Authorization"] = f"token {token}"
        self.headers["Accept"] = "application/vnd.github.v3+json"
    
    def parse_repo_url(self, url: str) -> tuple[str, str]:
        """Извлекает owner и repo из GitHub URL.
        
        Поддерживает форматы:
        - https://github.com/owner/repo
        - https://github.com/owner/repo.git
        - github.com/owner/repo
        """
        patterns = [
            r"github\.com/([^/]+)/([^/]+?)(?:\.git)?$",
            r"github\.com/([^/]+)/([^/]+?)/?$",
        ]
        
        for pattern in patterns:
            match = re.search(pattern, url)
            if match:
                return match.group(1), match.group(2)
        
        raise ValueError(f"Invalid GitHub URL: {url}")
    
    def get_repo_info(self, owner: str, repo: str) -> Dict[str, Any]:
        """Получает основную информацию о репозитории."""
        url = f"{self.BASE_URL}/repos/{owner}/{repo}"
        response = requests.get(url, headers=self.headers)
        response.raise_for_status()
        return response.json()
    
    def get_repo_languages(self, owner: str, repo: str) -> Dict[str, int]:
        """Получает статистику по языкам."""
        url = f"{self.BASE_URL}/repos/{owner}/{repo}/languages"
        response = requests.get(url, headers=self.headers)
        response.raise_for_status()
        return response.json()
    
    def get_repo_topics(self, owner: str, repo: str) -> List[str]:
        """Получает топики репозитория."""
        url = f"{self.BASE_URL}/repos/{owner}/{repo}/topics"
        headers = {**self.headers, "Accept": "application/vnd.github.mercy-preview+json"}
        response = requests.get(url, headers=headers)
        response.raise_for_status()
        return response.json().get("names", [])
    
    def get_contributors(self, owner: str, repo: str, limit: int = 5) -> List[Dict]:
        """Получает основных контрибьюторов."""
        url = f"{self.BASE_URL}/repos/{owner}/{repo}/contributors?per_page={limit}"
        response = requests.get(url, headers=self.headers)
        if response.status_code == 200:
            return response.json()
        return []
    
    def get_last_commits(self, owner: str, repo: str, limit: int = 5) -> List[Dict]:
        """Получает последние коммиты."""
        url = f"{self.BASE_URL}/repos/{owner}/{repo}/commits?per_page={limit}"
        response = requests.get(url, headers=self.headers)
        if response.status_code == 200:
            return response.json()
        return []
    
    def get_readme(self, owner: str, repo: str) -> Optional[str]:
        """Получает существующий README."""
        url = f"{self.BASE_URL}/repos/{owner}/{repo}/readme"
        response = requests.get(url, headers=self.headers)
        if response.status_code == 200:
            data = response.json()
            import base64
            return base64.b64decode(data["content"]).decode("utf-8")
        return None
    
    def analyze_repo(self, repo_url: str) -> Dict[str, Any]:
        """Полный анализ репозитория."""
        owner, repo = self.parse_repo_url(repo_url)
        
        info = self.get_repo_info(owner, repo)
        languages = self.get_repo_languages(owner, repo)
        topics = self.get_repo_topics(owner, repo)
        contributors = self.get_contributors(owner, repo)
        commits = self.get_last_commits(owner, repo)
        existing_readme = self.get_readme(owner, repo)
        
        # Вычисляем проценты языков
        total_bytes = sum(languages.values()) if languages else 1
        lang_percentages = {
            lang: round((bytes_count / total_bytes) * 100, 1)
            for lang, bytes_count in languages.items()
        }
        
        return {
            "owner": owner,
            "repo": repo,
            "full_name": info.get("full_name"),
            "description": info.get("description", ""),
            "url": info.get("html_url"),
            "stars": info.get("stargazers_count", 0),
            "forks": info.get("forks_count", 0),
            "watchers": info.get("watchers_count", 0),
            "open_issues": info.get("open_issues_count", 0),
            "created_at": info.get("created_at"),
            "updated_at": info.get("updated_at"),
            "language": info.get("language"),
            "license": info.get("license", {}).get("name") if info.get("license") else None,
            "homepage": info.get("homepage"),
            "is_fork": info.get("fork", False),
            "languages": lang_percentages,
            "topics": topics,
            "contributors_count": info.get("subscribers_count", 0),
            "top_contributors": contributors,
            "recent_commits": commits,
            "existing_readme": existing_readme,
            "default_branch": info.get("default_branch", "main"),
            "size_kb": info.get("size", 0),
        }
