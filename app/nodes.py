
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
import time
from groq import RateLimitError, APIConnectionError, APITimeoutError

from app.config import GROQ_API_KEY
from tenacity import retry, stop_after_attempt, wait_exponential, retry_if_exception_type
from app.logger import log_node, logger

llm = ChatGroq(
    model="openai/gpt-oss-120b",
    api_key=GROQ_API_KEY,
    temperature=0
)



@retry(
    stop=stop_after_attempt(3),
    wait=wait_exponential(min=1, max=8),
    retry=retry_if_exception_type(
    (RateLimitError, APIConnectionError, APITimeoutError)
    ),
    reraise=True
)

def invoke_with_retry(chain, state, max_retries=3):

    for attempt in range(max_retries):
        try:
            return chain.invoke(state)

        except (RateLimitError, APIConnectionError, APITimeoutError) as e:
            if attempt == max_retries - 1:
                raise

            wait_time = 2 ** attempt
            print(f"API error: {e}. Retrying in {wait_time} seconds...")
            time.sleep(wait_time)


@log_node
def generate_itinerary(state):
    prompt = ChatPromptTemplate.from_template("""
    Create a {days}-day trip itinerary for {destination}.

    Budget: {budget}
    Preferences: {preferences}

    Provide a day-wise itinerary with estimated costs.
    Stay within the given budget.
    """)

    chain = prompt | llm

    response = invoke_with_retry(chain, state)

    return {
        "itinerary": response.content,
        "revision_count": 0
    }

@log_node
def review_itinerary(state):
    prompt = ChatPromptTemplate.from_template("""
    Review this trip itinerary.

    Budget: {budget}
    Preferences: {preferences}
    Itinerary: {itinerary}

    Check whether it fits the budget and preferences.
    If changes are needed, explain them.
    Start your response with APPROVED if acceptable,
    otherwise start with REVISE.
    """)

    chain = prompt | llm

    response = invoke_with_retry(chain, state)

    feedback = response.content

    cleaned_feedback = feedback.strip().upper()
    cleaned_feedback = cleaned_feedback.replace("*", "")
    cleaned_feedback = cleaned_feedback.replace("#", "")
    cleaned_feedback = cleaned_feedback.strip()

    approved = cleaned_feedback.startswith("APPROVED")

    logger.info(
        "Review decision: %s",
        "APPROVED" if approved else "REVISION_REQUIRED"
    )

    return {
        "review_feedback": feedback,
        "approved": approved
    }

@log_node
def revise_itinerary(state):
    prompt = ChatPromptTemplate.from_template("""
    Improve this itinerary using the review feedback.

    Current itinerary:
    {itinerary}

    Review feedback:
    {review_feedback}

    Budget: {budget}
    Preferences: {preferences}

    Return the improved itinerary.
    """)

    chain = prompt | llm

    response = invoke_with_retry(chain, state)

    return {
        "itinerary": response.content,
        "revision_count": state["revision_count"] + 1
    }

