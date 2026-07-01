from langchain.chat_models import init_chat_model
from langchain_core.prompts import ChatPromptTemplate
from dotenv import load_dotenv
from pydantic import BaseModel,Field

load_dotenv()
class AIResponse(BaseModel):
    summary:str = Field(description="Summary of the user's message")
    sentiment: int = Field(description="Sentiment score from 0 (negative) to 100 (positive)")
    response: str = Field(description="Suggested response to the user")
    category: str = Field(description="Category of the inquiry (e.g., billing, technical, general)")
    action: str = Field(description="Recommended action for the support rep")

model = init_chat_model(model="gpt-4o-mini")
structured_model = model.with_structured_output(AIResponse)
template = ChatPromptTemplate.from_messages([
    ("system", "{system_prompt}"),
    ("user", "{user_prompt}")
])

def get_ai_response(system_prompt: str, user_prompt: str) -> str:
    chain = template | structured_model
    response = chain.invoke({
        "system_prompt": system_prompt, 
        "user_prompt": user_prompt
    })
    return response

def model_response(system_prompt, user_prompt):
    return get_ai_response(system_prompt, user_prompt)

print(model_response("You are a helpful assistant who provides concise and accurate answers", "What is the capital of Canada? Tell me a cool fact about it as well"))

