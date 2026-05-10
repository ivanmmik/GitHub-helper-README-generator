"""Flask приложение для GitHub Portfolio Helper."""
import os
import re
from flask import Flask, render_template, request, jsonify
from github_client import GitHubClient
from readme_generator import ReadmeGenerator

app = Flask(__name__)

# Получаем токен из окружения (опционально)
GITHUB_TOKEN = os.environ.get("GITHUB_TOKEN")


def validate_github_url(url: str) -> bool:
    """Проверяет, что URL — валидный GitHub репозиторий."""
    pattern = r"^(https?://)?(www\.)?github\.com/[^/]+/[^/]+/?$"
    return bool(re.match(pattern, url))


@app.route("/")
def index():
    """Главная страница."""
    return render_template("index.html")


@app.route("/api/analyze", methods=["POST"])
def analyze_repo():
    """API endpoint для анализа репозитория."""
    data = request.get_json()
    repo_url = data.get("url", "").strip()
    
    if not repo_url:
        return jsonify({"error": "URL is required"}), 400
    
    if not validate_github_url(repo_url):
        return jsonify({"error": "Invalid GitHub repository URL"}), 400
    
    try:
        client = GitHubClient(token=GITHUB_TOKEN)
        repo_data = client.analyze_repo(repo_url)
        
        # Генерируем README в разных стилях
        generator = ReadmeGenerator(template="modern")
        modern_readme = generator.generate(repo_data)
        
        generator.template = "minimal"
        minimal_readme = generator.generate(repo_data)
        
        generator.template = "detailed"
        detailed_readme = generator.generate(repo_data)
        
        return jsonify({
            "success": True,
            "data": repo_data,
            "readme_variants": {
                "modern": modern_readme,
                "minimal": minimal_readme,
                "detailed": detailed_readme,
            },
            "summary": generator._generate_summary(repo_data),
        })
    
    except ValueError as e:
        return jsonify({"error": str(e)}), 400
    except Exception as e:
        return jsonify({"error": f"Failed to analyze repository: {str(e)}"}), 500


@app.route("/result")
def result():
    """Страница с результатом."""
    return render_template("result.html")


if __name__ == "__main__":
    app.run(debug=True, port=5000)
