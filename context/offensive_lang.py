from pydantic import BaseModel


class OffensiveLanguageOutput(BaseModel):
    is_offensive: bool
    clean_text: str