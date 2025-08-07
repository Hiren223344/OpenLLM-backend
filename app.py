import os
import sys
from app import create_app
from app.config import Config

# Hugging Face Spaces configuration
port = int(os.environ.get("PORT", 8080))
app = create_app(Config)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=port)
