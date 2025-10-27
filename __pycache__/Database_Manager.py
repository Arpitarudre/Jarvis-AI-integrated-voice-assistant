import json
import os
from AI_Response import AIResponse

class DatasetManager:
    """Manage Q&A dataset - Add, Edit, Delete entries"""
    
    def __init__(self, dataset_path="qa_dataset.json"):
        self.dataset_path = dataset_path
        self.ai = AIResponse(dataset_path)
    
    def display_menu(self):
        """Display main menu"""
        print("\n" + "="*50)
        print("🤖 JARVIS Q&A DATASET MANAGER")
        print("="*50)
        print("1. View all categories")
        print("2. Add new Q&A")
        print("3. Test a query")
        print("4. View category details")
        print("5. Delete category")
        print("6. Export dataset statistics")
        print("7. Exit")
        print("="*50)
    
    def view_categories(self):
        """Display all categories in dataset"""
        print("\n📋 Available Categories:")
        print("-" * 50)
        for i, category in enumerate(self.ai.dataset.keys(), 1):
            keywords_count = len(self.ai.dataset[category].get("keywords", []))
            responses_count = len(self.ai.dataset[category].get("responses", []))
            print(f"{i}. {category}")
            print(f"   Keywords: {keywords_count} | Responses: {responses_count}")
        print("-" * 50)
    
    def add_new_qa(self):
        """Add new Q&A to dataset"""
        print("\n➕ Add New Q&A")
        print("-" * 50)
        
        category = input("Enter category name (e.g., sports, music): ").strip().lower()
        
        if category in self.ai.dataset:
            print(f"⚠ Category '{category}' already exists!")
            choice = input("Do you want to add to existing category? (yes/no): ")
            if choice.lower() != "yes":
                return
        
        print("\nEnter keywords (comma-separated):")
        keywords_input = input("Keywords: ")
        keywords = [k.strip() for k in keywords_input.split(",")]
        
        responses = []
        print("\nEnter responses (type 'done' when finished):")
        while True:
            response = input(f"Response {len(responses) + 1}: ")
            if response.lower() == "done":
                break
            responses.append(response)
        
        if not responses:
            print("❌ No responses added. Cancelled.")
            return
        
        # Add to dataset
        if category in self.ai.dataset:
            self.ai.dataset[category]["keywords"].extend(keywords)
            self.ai.dataset[category]["responses"].extend(responses)
        else:
            self.ai.dataset[category] = {
                "keywords": keywords,
                "responses": responses
            }
        
        # Save to file
        with open(self.dataset_path, 'w', encoding='utf-8') as file:
            json.dump(self.ai.dataset, file, indent=2)
        
        print(f"✓ Successfully added Q&A for category: {category}")
    
    def test_query(self):
        """Test a query against the dataset"""
        print("\n🧪 Test Query")
        print("-" * 50)
        
        query = input("Enter your query: ")
        
        # Get best match
        category, confidence = self.ai.find_best_match(query)
        
        print(f"\n🎯 Best Match: {category if category else 'None'}")
        print(f"📊 Confidence: {confidence:.2%}")
        
        # Get response
        response = self.ai.get_response(query)
        print(f"💬 Response: {response if response else 'No response found'}")
    
    def view_category_details(self):
        """View details of a specific category"""
        print("\n🔍 View Category Details")
        print("-" * 50)
        
        category = input("Enter category name: ").strip().lower()
        
        if category not in self.ai.dataset:
            print(f"❌ Category '{category}' not found!")
            return
        
        data = self.ai.dataset[category]
        print(f"\n📦 Category: {category}")
        print("-" * 50)
        
        print("\n🔑 Keywords:")
        for keyword in data.get("keywords", []):
            print(f"  - {keyword}")
        
        print("\n💬 Responses:")
        for i, response in enumerate(data.get("responses", []), 1):
            print(f"  {i}. {response}")
    
    def delete_category(self):
        """Delete a category from dataset"""
        print("\n🗑️  Delete Category")
        print("-" * 50)
        
        category = input("Enter category name to delete: ").strip().lower()
        
        if category not in self.ai.dataset:
            print(f"❌ Category '{category}' not found!")
            return
        
                    choice = input(f"⚠️  Are you sure you want to delete '{category}'? (yes/no): ")
        if choice.lower() == "yes":
            del self.ai.dataset[category]
            
            # Save to file
            with open(self.dataset_path, 'w', encoding='utf-8') as file:
                json.dump(self.ai.dataset, file, indent=2)
            
            print(f"✓ Category '{category}' deleted successfully!")
        else:
            print("❌ Deletion cancelled")
    
    def export_statistics(self):
        """Export dataset statistics"""
        print("\n📊 Dataset Statistics")
        print("=" * 50)
        
        total_categories = len(self.ai.dataset)
        total_keywords = sum(len(cat.get("keywords", [])) for cat in self.ai.dataset.values())
        total_responses = sum(len(cat.get("responses", [])) for cat in self.ai.dataset.values())
        
        print(f"Total Categories: {total_categories}")
        print(f"Total Keywords: {total_keywords}")
        print(f"Total Responses: {total_responses}")
        print(f"Average Keywords per Category: {total_keywords/total_categories:.1f}")
        print(f"Average Responses per Category: {total_responses/total_categories:.1f}")
        
        print("\n📈 Category Breakdown:")
        print("-" * 50)
        for category, data in self.ai.dataset.items():
            keywords_count = len(data.get("keywords", []))
            responses_count = len(data.get("responses", []))
            print(f"  {category}: {keywords_count} keywords, {responses_count} responses")
        
        # Export to file
        export_file = "dataset_statistics.txt"
        with open(export_file, 'w', encoding='utf-8') as f:
            f.write("JARVIS Q&A DATASET STATISTICS\n")
            f.write("="*50 + "\n\n")
            f.write(f"Total Categories: {total_categories}\n")
            f.write(f"Total Keywords: {total_keywords}\n")
            f.write(f"Total Responses: {total_responses}\n")
            f.write(f"Average Keywords per Category: {total_keywords/total_categories:.1f}\n")
            f.write(f"Average Responses per Category: {total_responses/total_categories:.1f}\n\n")
            f.write("Category Breakdown:\n")
            f.write("-"*50 + "\n")
            for category, data in self.ai.dataset.items():
                keywords_count = len(data.get("keywords", []))
                responses_count = len(data.get("responses", []))
                f.write(f"{category}: {keywords_count} keywords, {responses_count} responses\n")
        
        print(f"\n✓ Statistics exported to {export_file}")
    
    def run(self):
        """Run the dataset manager"""
        while True:
            self.display_menu()
            choice = input("\nEnter your choice (1-7): ").strip()
            
            if choice == "1":
                self.view_categories()
            elif choice == "2":
                self.add_new_qa()
            elif choice == "3":
                self.test_query()
            elif choice == "4":
                self.view_category_details()
            elif choice == "5":
                self.delete_category()
            elif choice == "6":
                self.export_statistics()
            elif choice == "7":
                print("\n👋 Goodbye!")
                break
            else:
                print("❌ Invalid choice. Please try again.")
            
            input("\nPress Enter to continue...")

if __name__ == "__main__":
    manager = DatasetManager()
