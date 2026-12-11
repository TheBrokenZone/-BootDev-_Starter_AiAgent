import os
from dotenv import load_dotenv
from openai import OpenAI
import argparse
from config import AI_MODEL
from prompts import systemPrompt
from callFunction import availableFunctions, callFunction
from sys import exit

def generateContent(client, messagesList, flags: dict[str, bool]) -> tuple[bool, list]:
	allCallsHandled: bool = False
	newMessages: list = []

	response = client.chat.completions.create(
		model=AI_MODEL,
		messages=messagesList,
		tools=availableFunctions,
	)

	if (not (response.usage == None)):
		currentMessage = response.choices[0].message
		newMessages.append(currentMessage)

		if (flags["verbose"]):
			print(f"User prompt: {messagesList[-1]["content"]}")
			promptTokens: int = response.usage.prompt_tokens
			responseTokens: int = response.usage.completion_tokens

			print(f"Prompt tokens: {promptTokens}\nResponse tokens: {responseTokens}")

		if (not (currentMessage.tool_calls == None)):
			for toolUse in currentMessage.tool_calls:
				toolResult: dict = callFunction(toolUse, flags["verbose"])
				newMessages.append(toolResult)

				if (toolResult["content"] == ""):
					raise Exception("Error: Something went wrong with the tool call.")
				else:
					if (flags["verbose"]):
						print(f"-> {toolResult['content']}")
		else:
			print(currentMessage.content)
			allCallsHandled = True


	else:
		raise RuntimeError("Usage is None. Potential failed API request")

	return (allCallsHandled, newMessages,)

def main():
	load_dotenv()
	apiKey = os.environ.get("OPENROUTER_API_KEY")

	if (apiKey == None):
		raise RuntimeError("Not able to find API Key")

	client = OpenAI(
		base_url="https://openrouter.ai/api/v1",
		api_key=apiKey,
	)

	parser = argparse.ArgumentParser(description="AiChatbot")
	parser.add_argument("userPrompt", type=str, help="Prompt from the user")
	parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
	args = parser.parse_args()

	flags: dict[str, bool] = {}
	flags["verbose"] = args.verbose

	messagesList: list[dict[str, str]] = [
					{"role": "system", "content": systemPrompt},
					{"role": "user", "content": args.userPrompt},
					]

	i: int = 0
	allCallsHandled: bool = False
	while ((i < 20) and (not allCallsHandled)):
		allCallsHandled, newMessages = generateContent(client, messagesList, flags)
		i += 1
		messagesList.extend(newMessages)

	if (i >= 20):
		exit(1)

main()
