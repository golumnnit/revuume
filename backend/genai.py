import os
from langchain.chains import LLMChain
from langchain_community.chat_models import ChatOCIGenAI
from langchain_core.prompts import PromptTemplate
from logger import logger
from dotenv import load_dotenv
load_dotenv()

def get_llm_args():
    return {
        "model_id": "meta.llama-3.1-70b-instruct",
        "service_endpoint": "https://inference.generativeai.us-chicago-1.oci.oraclecloud.com",
        "compartment_id": os.getenv("OCI_COMPARTMENT_ID"),
        "auth_type": "API_KEY",
        "auth_profile": os.getenv("OCI_PROFILE_NAME", "GENAI"),
    }

def build_review_prompt(commit_msg, description, diff):
    return f"""
Act as a senior software engineer reviewing a pull request.

Commit Message:
{commit_msg}

Jira Ticket Description:
{description}

Code Diff:
{diff}

Review the changes for:
- Best coding practices
- Build/compilation issues
- Logical correctness based on the context

Provide crisp, clear and concise review comments and if there are no changes required just say "looks good, no changes required":
"""

def call_llm(prompt):
    try:
        llm_args = get_llm_args()
        llm = ChatOCIGenAI(
            **llm_args,
            model_kwargs={"temperature": 0.1}
        )

        template = PromptTemplate(input_variables=["query"], template="{query}")
        llm_chain = LLMChain(llm=llm, prompt=template)
        response = llm_chain.invoke({"query": prompt})
        result = response["text"]
        logger.info(result)
        return result
    except Exception as err:
        logger.exception("LLM invocation failed")
        return "Error generating review comments."
