import json
import random
import datetime
from difflib import SequenceMatcher

class AIResponse:
    def __init__(self, dataset_path="qa_dataset.json"):
        """Initialize the AI Response system with Q&A dataset"""
        try:
            with open(dataset_path, 'r', encoding='utf-8') as file:
                self.dataset = json.load(file)
            print("✓ Q&A Dataset loaded successfully!")
        except FileNotFoundError:
            print("⚠ Q&A Dataset not found. Creating default dataset...")
            self.create_default_dataset(dataset_path)
            with open(dataset_path, 'r', encoding='utf-8') as file:
                self.dataset = json.load(file)
    
    def create_default_dataset(self, path):
        """Create a minimal default dataset if file doesn't exist"""
        default_data = {
            "greetings": {
                "keywords": ["hi", "hey", "hello"],
                "responses": ["Hello! How can I help you?"]
            },
            "identity": {
                "keywords": ["who are you", "your name"],
                "responses": ["I am Jarvis, your AI assistant."]
            },
            "capabilities": {
                "keywords": ["what can you do", "help"],
                "responses": ["I can answer questions, check weather, tell time, and much more!"]
            }
        }
        with open(path, 'w', encoding='utf-8') as file:
            json.dump(default_data, file, indent=2)
    
    def calculate_similarity(self, str1, str2):
        """Calculate similarity between two strings"""
        return SequenceMatcher(None, str1.lower(), str2.lower()).ratio()
    
    def find_best_match(self, query):
        """Find the best matching category for the query"""
        query_lower = query.lower()
        best_match = None
        best_score = 0
        best_category = None
        
        for category, data in self.dataset.items():
            keywords = data.get("keywords", [])
            for keyword in keywords:
                # Check if keyword is in query
                if keyword in query_lower:
                    score = len(keyword) / len(query_lower)
                    if score > best_score:
                        best_score = score
                        best_match = keyword
                        best_category = category
                
                # Check similarity
                similarity = self.calculate_similarity(query_lower, keyword)
                if similarity > best_score and similarity > 0.6:
                    best_score = similarity
                    best_match = keyword
                    best_category = category
        
        return best_category, best_score
    
    def get_response(self, query):
        """Get an appropriate response for the query"""
        category, confidence = self.find_best_match(query)
        
        # If good match found (confidence > 0.3)
        if category and confidence > 0.3:
            responses = self.dataset[category].get("responses", [])
            
            # Handle special cases
            if category == "time_general":
                return self.get_current_time()
            elif category == "date":
                return self.get_current_date()
            elif category == "math_simple":
                return self.calculate_math(query)
            
            # Return random response from the category
            if responses:
                return random.choice(responses)
        
        # If no good match found
        return None
    
    def get_current_time(self):
        """Get current time"""
        current_time = datetime.datetime.now().strftime("%I:%M %p")
        return f"The current time is {current_time}"
    
    def get_current_date(self):
        """Get current date"""
        current_date = datetime.datetime.now().strftime("%B %d, %Y")
        day = datetime.datetime.now().strftime("%A")
        return f"Today is {day}, {current_date}"
    
    def calculate_math(self, query):
        """Perform simple math calculations"""
        try:
            # Remove common words
            query = query.lower().replace("what is", "").replace("calculate", "")
            query = query.replace("plus", "+").replace("minus", "-")
            query = query.replace("multiply", "*").replace("times", "*")
            query = query.replace("divide", "/").replace("divided by", "/")
            query = query.strip()
            
            # Evaluate the expression
            result = eval(query)
            return f"The answer is {result}"
        except:
            return "I couldn't calculate that. Please try again with a clearer math expression."
    
    def add_to_dataset(self, category, keywords, responses):
        """Add new Q&A to the dataset"""
        self.dataset[category] = {
            "keywords": keywords,
            "responses": responses
        }
        
        # Save to file
        with open("qa_dataset.json", 'w', encoding='utf-8') as file:
            json.dump(self.dataset, file, indent=2)
        
        return "New Q&A added successfully!"

# Test function
if __name__ == "__main__":
    ai = AIResponse()
    
    # Test queries
    test_queries = [
        "Hello Jarvis",
        "Who are you?",
        "What can you do?",
        "Tell me a joke",
        "What time is it?",
        "I am feeling sad",
        "Thank you"
    ]
    
    print("\n--- Testing AI Response System ---\n")
    for query in test_queries:
        response = ai.get_response(query)
        print(f"Q: {query}")
        print(f"A: {response}\n")