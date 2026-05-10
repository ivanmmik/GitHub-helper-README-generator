"""Генератор README на основе данных репозитория."""
from typing import Dict, Any, List
from datetime import datetime


class ReadmeGenerator:
    """Генератор красивых README файлов."""
    
    TEMPLATES = {
        "modern": "modern",
        "minimal": "minimal",
        "detailed": "detailed",
    }
    
    def __init__(self, template: str = "modern"):
        self.template = template
    
    def generate(self, data: Dict[str, Any]) -> str:
        """Генерирует README на основе данных репозитория."""
        if self.template == "minimal":
            return self._minimal_template(data)
        elif self.template == "detailed":
            return self._detailed_template(data)
        else:
            return self._modern_template(data)
    
    def _modern_template(self, data: Dict[str, Any]) -> str:
        """Современный шаблон с бейджами."""
        owner, repo = data["owner"], data["repo"]
        
        lines = [
            f"# {repo}",
            "",
            f"{self._escape_description(data.get('description', ''))}",
            "",
            self._generate_badges(data),
            "",
            "## 📋 Описание",
            "",
            self._generate_summary(data),
            "",
            "## 🚀 Технологии",
            "",
            self._generate_tech_stack(data),
            "",
        ]
        
        if data.get("homepage"):
            lines.extend([
                "## 🌐 Демо",
                "",
                f"[Посмотреть демо]({data['homepage']})",
                "",
            ])
        
        lines.extend([
            "## 📊 Статистика",
            "",
            self._generate_stats(data),
            "",
            "## 🛠️ Установка",
            "",
            "```bash",
            f"git clone {data['url']}.git",
            f"cd {repo}",
            "# Установите зависимости",
            "```",
            "",
            "## 🤝 Контрибьюция",
            "",
            f"Приветствуются pull requests! См. [вклад контрибьюторов]({data['url']}/graphs/contributors)",
            "",
        ])
        
        if data.get("license"):
            lines.extend([
                "## 📄 Лицензия",
                "",
                f"Этот проект распространяется под лицензией {data['license']}.",
                "",
            ])
        
        lines.extend([
            "---",
            "",
            f"⭐️ [Поставьте звезду]({data['url']}/stargazers) если проект был полезен!",
            "",
        ])
        
        return "\n".join(lines)
    
    def _minimal_template(self, data: Dict[str, Any]) -> str:
        """Минималистичный шаблон."""
        owner, repo = data["owner"], data["repo"]
        
        lines = [
            f"# {repo}",
            "",
            f"{self._escape_description(data.get('description', ''))}",
            "",
            f"**⭐ {data['stars']}** · **🍴 {data['forks']}** · **{data.get('language', 'Various')}**",
            "",
            "## About",
            "",
            self._generate_summary(data),
            "",
            f"[View on GitHub]({data['url']})",
        ]
        
        return "\n".join(lines)
    
    def _detailed_template(self, data: Dict[str, Any]) -> str:
        """Подробный шаблон для больших проектов."""
        owner, repo = data["owner"], data["repo"]
        
        lines = [
            f"<div align=\"center\">",
            "",
            f"# {repo}",
            "",
            f"<p>{self._escape_description(data.get('description', ''))}</p>",
            "",
            self._generate_badges(data, centered=True),
            "",
            f"<img src=\"{data['url']}/raw/{data['default_branch']}/screenshot.png\" alt=\"Screenshot\" width=\"80%\">",
            "",
            "</div>",
            "",
            "## 📑 Содержание",
            "",
            "- [Описание](#описание)",
            "- [Функции](#функции)",
            "- [Технологии](#технологии)",
            "- [Установка](#установка)",
            "- [Использование](#использование)",
            "- [API](#api)",
            "- [Контрибьюция](#контрибьюция)",
            "- [Лицензия](#лицензия)",
            "",
            "## Описание",
            "",
            self._generate_summary(data),
            "",
            "## Функции",
            "",
            "- ✨ Основная функциональность",
            "- 🔧 Расширяемость",
            "- 📱 Поддержка мобильных устройств",
            "- 🚀 Высокая производительность",
            "",
            "## Технологии",
            "",
            self._generate_tech_stack(data),
            "",
            "## Установка",
            "",
            "### Требования",
            "",
            "- Node.js 16+ / Python 3.9+",
            "- Git",
            "",
            "### Быстрый старт",
            "",
            "```bash",
            f"git clone {data['url']}.git",
            f"cd {repo}",
            "npm install  # или pip install -r requirements.txt",
            "npm start    # или python main.py",
            "```",
            "",
            "## Использование",
            "",
            "```python",
            f"# Пример использования {repo}",
            "import library",
            "",
            "result = library.process()",
            "print(result)",
            "```",
            "",
            "## Контрибьюция",
            "",
            f"См. [CONTRIBUTING.md]({data['url']}/blob/{data['default_branch']}/CONTRIBUTING.md)",
            "",
            f"### Top Contributors",
            "",
            self._generate_contributors(data),
            "",
            "## Лицензия",
            "",
            f"{data.get('license', 'MIT License')}",
        ]
        
        return "\n".join(lines)
    
    def _generate_badges(self, data: Dict[str, Any], centered: bool = False) -> str:
        """Генерирует shields.io бейджи."""
        owner, repo = data["owner"], data["repo"]
        
        badges = [
            f"![Stars](https://img.shields.io/github/stars/{owner}/{repo}?style=for-the-badge&logo=github&color=gold)",
            f"![Forks](https://img.shields.io/github/forks/{owner}/{repo}?style=for-the-badge&logo=github&color=blue)",
        ]
        
        if data.get("language"):
            lang = data["language"].replace(" ", "%20")
            badges.append(
                f"![Language](https://img.shields.io/badge/Language-{lang}-informational?style=for-the-badge)"
            )
        
        if data.get("license"):
            license_name = data["license"].replace(" ", "%20")
            badges.append(
                f"![License](https://img.shields.io/badge/License-{license_name}-green?style=for-the-badge)"
            )
        
        separator = " " if not centered else "\n"
        return separator.join(badges)
    
    def _generate_tech_stack(self, data: Dict[str, Any]) -> str:
        """Генерирует список технологий."""
        languages = data.get("languages", {})
        topics = data.get("topics", [])
        
        lines = []
        
        if languages:
            lines.append("**Языки программирования:**")
            for lang, pct in sorted(languages.items(), key=lambda x: -x[1])[:5]:
                bar = "█" * int(pct / 10) + "░" * (10 - int(pct / 10))
                lines.append(f"- {lang}: {bar} {pct}%")
            lines.append("")
        
        if topics:
            lines.append("**Топики:** " + ", ".join([f"`{t}`" for t in topics[:8]]))
        
        return "\n".join(lines) if lines else "*Технологии не указаны*"
    
    def _generate_stats(self, data: Dict[str, Any]) -> str:
        """Генерирует блок статистики."""
        stats = [
            f"| Метрика | Значение |",
            f"|---------|----------|",
            f"| ⭐ Stars | {data['stars']:,} |",
            f"| 🍴 Forks | {data['forks']:,} |",
            f"| 👁️ Watchers | {data['watchers']:,} |",
            f"| 🐛 Open Issues | {data['open_issues']:,} |",
        ]
        
        if data.get("size_kb"):
            size_mb = data["size_kb"] / 1024
            stats.append(f"| 📦 Size | {size_mb:.1f} MB |")
        
        if data.get("created_at"):
            created = data["created_at"][:10]
            stats.append(f"| 📅 Created | {created} |")
        
        return "\n".join(stats)
    
    def _generate_summary(self, data: Dict[str, Any]) -> str:
        """Генерирует краткое описание проекта."""
        desc = data.get("description", "")
        lang = data.get("language", "")
        topics = data.get("topics", [])
        
        parts = []
        
        if desc:
            parts.append(desc)
        else:
            parts.append(f"**{data['repo']}** — проект, созданный для решения конкретных задач.")
        
        if lang:
            parts.append(f"Основной язык разработки: **{lang}**.")
        
        if topics:
            main_topics = ", ".join(topics[:3])
            parts.append(f"Ключевые темы: {main_topics}.")
        
        parts.append(f"Проект имеет **{data['stars']}** звёзд и **{data['forks']}** форков.")
        
        return " ".join(parts)
    
    def _generate_contributors(self, data: Dict[str, Any]) -> str:
        """Генерирует список контрибьюторов."""
        contributors = data.get("top_contributors", [])
        
        if not contributors:
            return "*Информация о контрибьюторах недоступна*"
        
        lines = []
        for c in contributors[:5]:
            login = c.get("login", "")
            avatar = c.get("avatar_url", "")
            profile = c.get("html_url", "")
            contributions = c.get("contributions", 0)
            lines.append(
                f"<a href=\"{profile}\"><img src=\"{avatar}&s=64\" width=\"32\" height=\"32\" alt=\"@{login}\"> @{login} ({contributions})</a>"
            )
        
        return " · ".join(lines)
    
    def _escape_description(self, desc: str) -> str:
        """Экранирует спецсимволы в описании."""
        return desc if desc else ""
    
    def generate_profile_summary(self, repos_data: List[Dict[str, Any]]) -> str:
        """Генерирует summary для GitHub профиля."""
        total_stars = sum(r.get("stars", 0) for r in repos_data)
        total_forks = sum(r.get("forks", 0) for r in repos_data)
        
        all_languages = {}
        for repo in repos_data:
            for lang, pct in repo.get("languages", {}).items():
                all_languages[lang] = all_languages.get(lang, 0) + pct
        
        top_langs = sorted(all_languages.items(), key=lambda x: -x[1])[:5]
        
        lines = [
            "# GitHub Profile Summary",
            "",
            f"**Всего репозиториев:** {len(repos_data)}",
            f"**Общее количество звёзд:** {total_stars:,} ⭐",
            f"**Общее количество форков:** {total_forks:,} 🍴",
            "",
            "## 🏆 Топ репозиториев",
            "",
        ]
        
        sorted_repos = sorted(repos_data, key=lambda x: -x.get("stars", 0))[:5]
        for repo in sorted_repos:
            lines.append(
                f"- [{repo['repo']}]({repo['url']}) — {repo.get('description', 'No description')} "
                f"({repo['stars']} ⭐)"
            )
        
        lines.extend([
            "",
            "## 💻 Технологический стек",
            "",
        ])
        
        for lang, _ in top_langs:
            lines.append(f"- {lang}")
        
        return "\n".join(lines)
