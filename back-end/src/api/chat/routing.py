from fastapi import APIRouter
# import uuid
from typing import List
from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session, select
# from langgraph.checkpoint.memory import InMemorySaver

from api.db import get_session
from api.ai.agents import get_supervisor
from api.ai.schemas import EmailMessageSchema, SupervisorMessageSchema
from api.ai.services import generate_email_message
from .models import ChatMessagePayload, ChatMessage,ChatMessageListItem




router=APIRouter()


@router.get('/')
def checkhealth():
    return {'status':"ok"}

@router.get("/recent/",response_model=List[ChatMessageListItem])
def chat_list_messages(session: Session = Depends(get_session)):
    query = select(ChatMessage) # sql -> query
    results = session.exec(query).fetchall()[:10]
    return results






@router.post("/", response_model=SupervisorMessageSchema)
def chat_create_message(
    payload:ChatMessagePayload,
    session: Session = Depends(get_session)
    ):
    data = payload.model_dump() # pydantic -> dict
    obj = ChatMessage.model_validate(data)
    session.add(obj)
    session.commit()

    # thread_id = uuid.uuid4()
    supe = get_supervisor()
    msg_data = {
        "messages": [
            {"role": "user",
            "content": f"{payload.message}" 
          },
        ]
    }
    result = supe.invoke(msg_data)
    if not result:
        raise HTTPException(status_code=400, detail="Error with supervisor")
    messages = result.get("messages")
    if not messages:
        raise HTTPException(status_code=400, detail="Error with supervisor")
    # Assuming `messages` is the list you printed above (i.e. result["messages"])
    last_message = messages[-1]

    if isinstance(last_message.content, list):
        final_text = "".join(
            block.get("text", "")
            for block in last_message.content
            if isinstance(block, dict) and block.get("type") == "text"
        )
    else:
        final_text = str(last_message.content)

    return {"content": final_text}    
        
    
    
    
    
    
    
    
    
