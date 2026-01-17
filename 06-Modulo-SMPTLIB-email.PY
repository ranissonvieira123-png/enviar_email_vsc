import smtplib
from getpass import getpass

meu_email = 'ranisson_fla@outlook.com.br'
senha_email = getpass('Digite sua senha do email: ')

#Destinatarios

lista_destinatario = ['ranisson_fla@outlook.com.br','professorakatia2014@outlook.com']

for destinario in lista_destinatario:
    smtp = smtplib.SMTP('smtp-mail.outlook.com', 587)
    smtp.ehlo()
    smtp.starttls()
    smtp.ehlo()
    smtp.login(meu_email, senha_email)

#criar a mensagem

assunto = 'Curso de Linguagem Python'
conteudo = 'Email enviado com Python'
mensagem = f'Subject: {assunto}\n\n\n{conteudo}'


#Enviar email

smtp.sendmail(meu_email, destinario, mensagem)
smtp.close()