from fastapi import FastAPI

app = FastAPI()

BOOKS = [
    {"title":"a", "author": "b" , "category": "help" },
    {"title":"h", "author": "b" , "category": "save" },
    {"title":"s", "author": "c" , "category": "save" },
    {"title":"d", "author": "c" , "category": "help" }
]

@app.get("/")
async def root():
    return {"message": "Hello World"}


@app.get("/books/")
async def get_books_by_query_params_cat(category: str):
    data=[]
    for book in BOOKS:
        if book["category"]==category:
            data.append(book)
    return {"message": data}

@app.get("/books/{author}")
async def get_books_by_query_and_path_params_cat(author:str, category: str):
    data=[]
    for book in BOOKS:
        if (book["category"]==category) and (book["author"]==author):
            data.append(book)
    return {"message": data}