from models.init_model import model

question = input("You: ")
print(model.invoke(question))
