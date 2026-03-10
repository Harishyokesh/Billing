from django.shortcuts import render
from .forms import BillForm
from .models import Bill
from reportlab.pdfgen import canvas
from django.core.mail import EmailMessage

def generate_bill(request):

    if request.method == "POST":

        form = BillForm(request.POST)

        if form.is_valid():

            bill = form.save()

            file_name = f"invoice_{bill.id}.pdf"

            c = canvas.Canvas(file_name)

            c.drawString(200,800,"Electronic Invoice")
            c.drawString(100,750,f"Customer Name : {bill.customer_name}")
            c.drawString(100,720,f"Product : {bill.product}")
            c.drawString(100,690,f"Amount Paid : ₹{bill.amount}")

            c.save()

            email = EmailMessage(
                "Your Invoice",
                "Please find your invoice attached.",
                "yourgmail@gmail.com",
                [bill.email]
            )

            email.attach_file(file_name)
            email.send()

            return render(request,"success.html")

    else:
        form = BillForm()

    return render(request,"bill.html",{'form':form})
