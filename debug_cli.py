from src.cli.main import TodoConsoleApp

app = TodoConsoleApp()

# Simulate the test scenario
print("Testing handle_complete_todo with non-existent ID...")

# Add no items to ensure ID 999 doesn't exist
app.handle_complete_todo  # This won't work as we need to mock input

# Let's manually test the service
try:
    app.service.update_item_status(999, True)
except Exception as e:
    print(f"Exception type: {type(e)}")
    print(f"Exception message: {str(e)}")