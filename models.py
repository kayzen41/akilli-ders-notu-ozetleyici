from typing import Literal
from pydantic import BaseModel, Field


class KeyConcept(BaseModel):
    term: str = Field(description="Ders notundaki önemli kavram")
    explanation: str = Field(description="Kavramın öğrenci seviyesinde kısa açıklaması")


class QuizQuestion(BaseModel):
    question: str = Field(description="PDF içeriğine dayalı quiz sorusu")
    options: list[str] = Field(description="4 adet çoktan seçmeli cevap seçeneği")
    answer_index: int = Field(description="Doğru cevabın options listesindeki 0 tabanlı index değeri")
    answer: str = Field(description="Doğru cevap metni")
    explanation: str = Field(description="Doğru cevabın kısa açıklaması")
    difficulty: Literal["Kolay", "Orta", "Zor"] = Field(description="Soru zorluk seviyesi")


class StudyGuide(BaseModel):
    title: str = Field(description="Ders notuna uygun kısa başlık")
    short_summary: str = Field(description="5-7 cümlelik kısa özet")
    detailed_summary: list[str] = Field(description="Madde madde detaylı konu özeti")
    key_concepts: list[KeyConcept] = Field(description="Ana kavramlar ve açıklamaları")
    quiz: list[QuizQuestion] = Field(description="Çoktan seçmeli quiz soruları")
