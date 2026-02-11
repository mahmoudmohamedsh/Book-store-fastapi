## Start the Project

### 1) Check python version
```bash
py -V
```
it should output :  `Python 3.13.7`

### 2) Generate the vertial envirnment
```bash
py -3.13 -m venv .venv
```

### 3) Activate the envirnment
```bash
.\.venv\Scripts\activate
```
### 4) Install package

```bash
pip install -r .\requirements.txt
```

### 5) Run project 

```bash
uvicorn src.main:app --reload
```