## RDAI

This Git repository contains resources to setup a fastapi server endpoint to perform speech-to-text predictions on audio wav files using the [openai/whisper-tiny](https://huggingface.co/openai/whisper-tiny) model.

### 1. Clone the Git Repository

    git clone https://github.com/chiaboonyang/speech-to-text.git
    cd speech-to-text

### 2. Build the Server Container

    docker build -f Dockerfile -t speech-to-text:0.1.0 .

### 3. Run the Server Container

Add additional GPU flags if necessary.

    docker run -it -p 8080:8080 --rm speech-to-text:0.1.0

### 4. CURL the Server Endpoint With Sample Data File

Data File Source: https://www.kaggle.com/datasets/pavanelisetty/sample-audio-files-for-speech-recognition

    curl -X POST "http://127.0.0.1:8080/speech-to-text" -H "Content-Type: multipart/form-data" -F "wav=@harvard.wav"
    curl -X POST "http://127.0.0.1:8080/speech-to-text" -H "Content-Type: multipart/form-data" -F "wav=@jackhammer.wav"