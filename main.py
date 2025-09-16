import os
import requests

def get_token_from_file(path):
    try:
        with open(path, 'r') as f:
            return f.read().strip()
    except Exception:
        return None

def download_github_repo_as_zip(repo_owner, repo_name, branch="main", token=None, output_zip="repo_code.zip"):
    """
    Download a GitHub repository as ZIP using a personal access token.
    Token priority:
      1) token arg
      2) env var GITHUB_TOKEN
      3) file at ./.github_token (or path you set)
    """
    # token priority
    if not token:
        token = os.getenv("GITHUB_TOKEN")
    if not token:
        token = get_token_from_file(".github_token")
    if not token:
        raise ValueError("GitHub token not provided. Set GITHUB_TOKEN env var or create a local .github_token file.")

    # GitHub API URL for zipball
    url = f"https://api.github.com/repos/{repo_owner}/{repo_name}/zipball/{branch}"

    headers = {"Authorization": f"token {token}", "Accept": "application/vnd.github.v3+json"}

    print(f"⬇️ Downloading {repo_owner}/{repo_name}@{branch} ...")
    resp = requests.get(url, headers=headers, stream=True)
    if resp.status_code == 200:
        with open(output_zip, "wb") as f:
            for chunk in resp.iter_content(chunk_size=8192):
                if chunk:
                    f.write(chunk)
        print(f"✅ Repo downloaded as {output_zip}")
    else:
        # Helpful debug info
        print(f"❌ Failed to download repo. Status: {resp.status_code}")
        try:
            print("Response:", resp.json())
        except Exception:
            print("Response text:", resp.text)

if __name__ == "__main__":
    # Option A (recommended): set environment variable before running
    # Linux/Mac: export GITHUB_TOKEN=ghp_...yourtoken...
    # Windows CMD: set GITHUB_TOKEN=ghp_...yourtoken...
    #
    # Option B: create a file named ".github_token" in same dir containing only the token (restrict file perms)
    #
    # Option C (not recommended) uncomment and paste your token here (do not commit)
    # token = "paste_your_token_here"

    token = None  # or set token = "your_token_here" (unsafe)

    # Replace these with the repo you want
    owner = "TeamZyro"
    repo = "WAIFU"
    branch = "master"
    output = "waifu_repo.zip"

    download_github_repo_as_zip(owner, repo, branch=branch, token=token, output_zip=output)
