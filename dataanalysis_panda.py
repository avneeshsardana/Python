import pandas as pd
import csv
import smtplib
mydataset = {
  'cars': ["BMW", "Volvo", "Ford"],
  'passings': [3, 7, 2]
}

myvar = pd.DataFrame(mydataset)

print(myvar)


import http.server
import socketserver

port = 8000

# with socketserver.TCPServer(('', port), http.server.SimpleHTTPRequestHandler) as httpd:
#     print(f"Serving at port {port}")
#     httpd.serve_forever()

# data = pd.read_csv('/Users/avneeshkumar/Downloads/username.csv')
# print(data['Username'])

SMTP_SERVER = "smtp.gmail.com"   # or your SMTP server
SMTP_PORT = 587
EMAIL_USER = "your_email@gmail.com"
EMAIL_PASS = "your_password"   # use app password if Gmail
TO_EMAIL = "abc.com"   # recipient email

def sendemail(row):
   
   subject = f"User with identifier{target_found}"
   body = ( 
      f"Details of roq \n\n"
   )

   msg = MIMEMultipart()
   msg["From"] = EMAIL_USER
   msg["To"] = TO_EMAIL
   msg["Subject"] = subject
   msg.attach(body)


   try:
      with smtplib.SMTP(SMTP_SERVER, SMTP_PORT) as server:
         server.login(EMAIL_USER,EMAIL_PASS)
         server.sendmail(EMAIL_USER,TO_EMAIL,msg)
   except Exception as e:
      print(f" Failed to send email {e}")


def checkandsend():

  file_path = '/Users/avneeshkumar/Downloads/username.csv'
  with open(file_path,newline='') as file:
      # cust_read = csv.reader(file,delimiter=';')
      cust_read = csv.DictReader(file, delimiter=';')
      for row in cust_read:
        if row["Username"] == "booker12":
          sendemail(row)
       # print(', '.join(row))

    # cust_read = pd.read_csv(file)
    # print(cust_read['Identifier'].tolist())
   # for row in cust_read:
    #  column_data =row['Identifier'].tolist()
     # print(column_data)

# with open('/Users/avneeshkumar/Downloads/test.txt','r') as file:
#    data = file.read()
#    print("pdf read", data)

if __name__ == "__main__":
   checkandsend()
  