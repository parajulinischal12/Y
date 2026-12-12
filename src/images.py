import os

from dotenv import load_dotenv
from imagekitio import ImageKit

load_dotenv()

IMAGEKIT_PRIVATE_KEY = os.environ["IMAGEKIT_PRIVATE_KEY"]
IMAGEKIT_PUBLIC_KEY = os.environ["IMAGEKIT_PUBLIC_KEY"]
IMAGEKIT_URL = os.environ["IMAGEKIT_URL"]

imagekit = ImageKit(private_key=IMAGEKIT_PRIVATE_KEY)