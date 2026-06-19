from pydantic import BaseModel, field_validator


class Quote(BaseModel):
    text: str
    author: str

    @field_validator("text")
    @classmethod
    def text_must_be_meaningful(cls, v):
        if len(v.strip()) < 5:
            raise ValueError("text가 너무 짧습니다")
        if v == "광고":
            raise ValueError("광고는 거부")
        return v.strip()  # 자동 정제

    @field_validator("author")
    @classmethod
    def author_capitalized(cls, v):
        return v.title()  # First Last 형태로


q = Quote(text="  안녕 ", author="alice smith")
print(q.text)    # '안녕'
print(q.author)  # 'Alice Smith'
