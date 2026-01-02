from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates

app = FastAPI()

templates = Jinja2Templates(directory = "templates")

@app.get("/", response_class = HTMLResponse)

def home(request: Request):
    return templates.TemplateResponse(
        "index.html",
        {"request": request}
    )

@app.post("/crawl", response_class = HTMLResponse)
def crawl(request: Request, url: str = Form(...)):
    print("URL nhận được:", url)
    return templates.TemplateResponse(
        "index.html",
        {
            "request": request
            }
    )