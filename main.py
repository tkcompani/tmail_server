import requests
import sendEmail


getURL = "https://kwotit.app/api/pending-emails/"
postURL = "https://kwotit.app/api/mark-sent/"

users = requests.get(getURL)
for u in users:
    #send welcome emails to each user
    sendEmail.send_email(whom_to=u["email"], username=u["name"])

    #mark their status as sent
    requests.post(postURL, json={"id": u["id"]})

