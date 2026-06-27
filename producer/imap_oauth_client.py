import imaplib
from config.config import EMAIL
from producer.token_manager import get_access_token


def connect_imap_oauth():

    access_token = get_access_token()

    auth_string = f"user={EMAIL}\x01auth=Bearer {access_token}\x01\x01"

    imap = imaplib.IMAP4_SSL("imap.gmail.com", 993)
    imap.authenticate("XOAUTH2", lambda x: auth_string)

    print("IMAP OAuth connection successful")

    return imap