# Imports
import requests
import json
from pprint import pprint


AGENT_ID = "agente_pdf"
ENDPOINT = f"http://localhost:7777/agents/{AGENT_ID}/runs"


# 2 - Conexão com o AGNO
def get_response_stream(message: str):
    response = requests.post(
        url=ENDPOINT,
        data={
            "message":message,
            "stream": "true" #serve para verificar o passo a passo
        },
        stream=True
    )

    for line in response.iter_lines():
        if line:
            if line.startswith(b'data: '):
                data = line[6:]
                try:
                    event = json.loads(data)
                    yield event
                except json.JSONDecodeError:
                    continue


# 4 - Printa a resposta
"""
RunStarted
ToolCallStarted
ToolCallCompleted
RunContent
RunContentCompleted
MemoryUpdateStarted
MemoryUpdateCompleted
RunCompleted


"""



def print_streaming_response(message: str):
    for event in get_response_stream(message):
        event_type = event.get("event", '')
        
        #Início da execução
        if event_type == "RunStarted":
            print("Execução iniciada...")
            print("-"*50)
        
        elif event_type == "RunContent":
            content = event.get("content", "")
            if content:
                print(content, end='', flush=True)
        
        elif event_type == "ToolCallStarted":
            tool = event.get("tool", {})
            tool_name = tool.get("tool_name", "Unknown")
            tool_args = tool.get("tool_args", {})
            print(f"TOOL INICIADA: {tool_name}")
            print(f"ARGUMENTOS: {json.dumps(tool_args, indent=2)}")
            
        elif event_type == "ToolCallCompleted":
            tool_name = event.get("tool", {}).get("tool_name")
            print(f"TOOL CONCLUÍDA: {tool_name}")         
            print("-"*50)

        if event_type == "RunCompleted":
            print("Execução concluída...")
            print("-"*50)
            metrics = event.get("metrics", {})
            if metrics:
                print(f"MÉTRICAS: {json.dumps(metrics, indent=2)}")
            print("-"*50)





# 5 - Run (loop)

if __name__ == "__main__":
#    while True:
    message = input("Digite uma mensagem: ")
    print_streaming_response(message)
