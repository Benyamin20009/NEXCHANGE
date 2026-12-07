from pydantic import BaseModel, Field

class DemoOrderCreate(BaseModel):
    telegram_user_id: int = Field(gt=0)
    service: str = Field(min_length=2, max_length=80)
    side: str = Field(pattern="^(BUY|SELL|EXCHANGE)$")
    amount: str = Field(min_length=1, max_length=40)
