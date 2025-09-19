import requests
import os
from dotenv import load_dotenv
load_dotenv()

BITBUCKET_ACCESS_TOKEN = os.getenv("BITBUCKET_ACCESS_TOKEN")
HEADERS = {
    "Authorization": f"Bearer {BITBUCKET_ACCESS_TOKEN}",
    "Content-Type": "application/json"
}

def parse_pr_url(url):
    parts = url.strip("/").split("/")
    pr_id = parts[-1]
    repo_slug = parts[-3]
    workspace = parts[-5]
    print(pr_id,repo_slug,workspace)
    return workspace, repo_slug, pr_id

def get_pr_details(workspace, repo_slug, pr_id):
    url = f"https://bitbucket.oci.oraclecorp.com/rest/api/1.0/projects/{workspace}/repos/{repo_slug}/pull-requests/{pr_id}"
    print(url)
    print(HEADERS)
    res = requests.get(url, headers=HEADERS)
    res.raise_for_status()
    return res.json()

def get_pr_diff(workspace, repo_slug, pr_id):
    url = f"https://bitbucket.oci.oraclecorp.com/rest/api/1.0/projects/{workspace}/repos/{repo_slug}/pull-requests/{pr_id}/diff"
    print(url)
    res = requests.get(url, headers=HEADERS)
    res.raise_for_status()
    return res.text

def post_pr_comment(workspace, repo_slug, pr_id, text):
    url = f"https://bitbucket.oci.oraclecorp.com/rest/api/1.0/projects/{workspace}/repos/{repo_slug}/pull-requests/{pr_id}/comments"
    print(url)
    payload = {"text": text}
    res = requests.post(url, json=payload, headers=HEADERS)
    res.raise_for_status()
