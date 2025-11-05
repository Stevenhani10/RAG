# RAG 

This is implementation of the RAG model for question answering.

## Requirements 

- Python 3.8 or later


#### Install Python from Miniconda 
1) Download and install Miniconda from [Miniconda Link](https://www.anaconda.com/docs/getting-started/miniconda/main)
2) create a new enviroment using the following command:
```bash
$ conda create -n RAG python=3.8
```
3) Activate the new enviroment: 
```bash
$ conda activate RAG
```

### (Optional) Setup you command line for better readability
```bash
export PS1="\[\033[01;32m\]\u@\h:\w\n\[\033[00m\]\$"
```

## Installation
### Install the required packages

```bash
$ pip istall -r requirements.txt
```

### Setup the environment variables
```bash
$ cp .env.example .env
``` 

setup your environment variables like `env` file. Like `OPENAI_API_KEY` value. 

## Run the FastAPI server
```bash
$ uvicorn main:app --reload --host 0.0.0.0 --port 8000
```