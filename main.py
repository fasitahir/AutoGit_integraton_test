"""Main execution script for AI Git Agent"""
import os
from dotenv import load_dotenv
from agent import AIGitAgent

# Load environment variables
load_dotenv()


# Main execution
if __name__ == "__main__":
    print("="*60)
    print("🤖 AI Git Agent - Powered by Groq LLM")
    print("   🔍 Smart Error Detection & Solutions")
    print("="*60)
    
    # Load API key from .env
    api_key = os.getenv("GROQ_API_KEY")
    
    if not api_key:
        print("\n❌ GROQ_API_KEY not found in .env file!")
        print("📝 Create a .env file with: GROQ_API_KEY=your_key_here")
        print("🔑 Get your key from: https://console.groq.com/")
        exit()
    
    print("✅ API key loaded from .env")
    print("\n📚 Available Commands:")
    print("   • 'push my code' - Push code to GitHub with smart error handling")
    print("   • 'diagnose' - Check Git configuration for issues")
    print("   • 'status' - Check repository status")
    print("   • 'generate docs' - Create detailed PDF documentation of changes")
    print("   • Any Git-related request in natural language!")
    
    agent = AIGitAgent(groq_api_key=api_key)
    
    while True:
        print("\n" + "-"*60)
        command = input("\n💬 You: ").strip()
        
        if command.lower() in ['exit', 'quit', 'bye']:
            print("\n👋 Goodbye!")
            break
        
        if command:
            try:
                agent.run(command)
            except Exception as e:
                print(f"\n❌ Error: {str(e)}")
