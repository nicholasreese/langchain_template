from langchain_core.prompts import PromptTemplate

# Define a simple prompt template
template = "Tell me a {adjective} story about a {animal}."
prompt = PromptTemplate.from_template(template)

# Format the prompt with specific values
formatted_prompt = prompt.format(adjective="funny", animal="dog")
print(formatted_prompt)

# Example with a chat prompt template
from langchain_core.prompts import ChatPromptTemplate, HumanMessagePromptTemplate, SystemMessagePromptTemplate

chat_template = ChatPromptTemplate.from_messages(
    [
        SystemMessagePromptTemplate.from_template("You are a helpful assistant that answers questions about {topic}."),
        HumanMessagePromptTemplate.from_template("What is the capital of: {country}?")
        
    ]
)

# Format the chat prompt
formatted_chat_prompt = chat_template.invoke({"topic": "geography", "country": "France"})
print(formatted_chat_prompt)