from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from bitbucket import parse_pr_url, get_pr_details, get_pr_diff, post_pr_comment
from genai import build_review_prompt, call_llm
from logger import logger
import uvicorn
import os
from dotenv import load_dotenv
load_dotenv()

class ReviewRequest(BaseModel):
    url: str

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/api/review-pr")
async def review_pull_request(payload: ReviewRequest):
    try:
        workspace, repo_slug, pr_id = parse_pr_url(payload.url)
        pr_data = get_pr_details(workspace, repo_slug, pr_id)
        print("pr data is ",pr_data)
        diff_data = get_pr_diff(workspace, repo_slug, pr_id)

        commit_msg = pr_data['title']
        description = pr_data.get('description', '')
        prompt = build_review_prompt(commit_msg, description, diff_data)
        print("prompt is ",prompt)

        review_comments = call_llm(prompt)
        post_pr_comment(workspace, repo_slug, pr_id, review_comments)

        return {"message": "Review complete and comment posted on PR.", "comments": review_comments}
    except Exception as e:
        logger.exception("Exception during PR review")
        return {"error": str(e)}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=int(os.getenv("PORT", 8000)))