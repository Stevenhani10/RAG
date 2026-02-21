from abc import ABC, abstractmethod
# use this interface to implement different LLM providers, such as OpenAI, HuggingFace, etc.

class LLMInterface(ABC):

# The @ is a decorator that allows us to define abstract methods in the interface, which must be implemented by any class that inherits from this interface.
# This ensures that all LLM providers will have a consistent set of methods for generating text and embedding text, regardless of the underlying implementation.
    @abstractmethod
    def set_generation_model(self, model_id: str):
        pass

    @abstractmethod
    def set_embedding_model(self, model_id: str, embedding_size: int):
        pass
# temparature is a parameter that controls the randomness of the generated text. 
# A higher temperature will result in more random and creative text, while a lower temperature will result in more deterministic and conservative text.

    @abstractmethod
    def generate_text(self, prompt: str, chat_history: list=[], max_output_tokens: int=None,
                            temperature: float = None):
        pass

    @abstractmethod
    def embed_text(self, text: str, document_type: str = None):
        pass
# construct prompt is used to make a preprocessing step before sending the prompt to the LLM.
# This can be used to add special tokens, format the prompt in a specific way, or add additional information to the prompt based on the role of the user (e.g., system, user, assistant).
    @abstractmethod
    def construct_prompt(self, prompt: str, role: str):
        pass