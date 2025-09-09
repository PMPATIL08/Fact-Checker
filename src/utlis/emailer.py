import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.image import MIMEImage
from typing import List, Tuple
from pathlib import Path

from src.utils.config import settings


def send_newsletter(html_content: str, recipients: List[str], movers_chart: str, candle_charts: List[Tuple[str, str]]):
    """
    Sends an HTML email newsletter with inline images.
    :param html_content: HTML string for the newsletter body
    :param recipients: list of recipient email addresses
    :param movers_chart: file path to the top movers chart
    :param candle_charts: list of tuples (symbol, file_path) for candlestick charts
    """
    # Create the main message container
    msg = MIMEMultipart('related')
    msg['Subject'] = '📈 Crypto Market Newsletter'
    msg['From'] = settings.mail_sender
    msg['To'] = ', '.join(recipients)

    # Add alternative MIME for HTML and plain text
    msg_alt = MIMEMultipart('alternative')
    msg.attach(msg_alt)
    msg_alt.attach(MIMEText('Your email client does not support HTML.', 'plain'))
    msg_alt.attach(MIMEText(html_content, 'html'))

    # Helper function to attach inline images
    def attach_image(file_path: str, cid: str):
        with open(file_path, 'rb') as f:
            img = MIMEImage(f.read())
            img.add_header('Content-ID', f'<{cid}>')
            img.add_header('Content-Disposition', 'inline', filename=Path(file_path).name)
            msg.attach(img)

    # Attach movers chart
    attach_image(movers_chart, 'movers_chart')

    # Attach candlestick charts
    for symbol, path in candle_charts:
        attach_image(path, f'candle_{symbol.lower()}')

    # Connect and send email
    with smtplib.SMTP_SSL(settings.mail_smtp_host, settings.mail_smtp_port) as server:
        server.login(settings.mail_sender, settings.mail_password)
        server.sendmail(settings.mail_sender, recipients, msg.as_string())

    print(f"Newsletter successfully sent to {len(recipients)} recipients.")
