class ClaudeChat:
    """A class to manage Claude API interactions with automatic client and model initialization."""
    
    def __init__(self, client=None, model=None):
        """
        Initialize the ClaudeChat instance with a client and model.
        
        Args:
            client: The Anthropic API client instance
            model: The model name to use (e.g., 'claude-3-5-sonnet-20241022')
        """
        if client is None:
            from anthropic import Anthropic
            client = Anthropic()
        if model is None:
            model = "claude-haiku-4-5"
        self._client = client
        self._model = model
    
    def add_user_message(self, messages, text):
        """Add a user message to the messages list."""
        user_message = {"role": "user", "content": text}
        messages.append(user_message)
    
    def add_assistant_message(self, messages, text):
        """Add an assistant message to the messages list."""
        assistant_message = {"role": "assistant", "content": text}
        messages.append(assistant_message)
    
    def chat(self, messages, system=None, temperature=1.0, stop_sequences=None):
        """
        Send a chat request to Claude using the initialized client and model.
        
        Args:
            messages: List of message dictionaries
            system: Optional system prompt
            temperature: Sampling temperature (default: 1.0)
            stop_sequences: Optional list of stop sequences
            
        Returns:
            The assistant's text response
        """
        params = {
            "model": self._model,
            "max_tokens": 1000,
            "messages": messages,
            "temperature": temperature
        }
        
        if stop_sequences:
            params["stop_sequences"] = stop_sequences
        
        if system:
            params["system"] = system
        
        message = self._client.messages.create(**params)
        return message.content[0].text