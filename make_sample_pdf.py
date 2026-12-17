"""Create a sample employee handbook PDF to chat with.

Swap handbook.pdf for your own PDF and the rest of the project
works exactly the same.
"""
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.pdfgen import canvas

PAGES = [
    ("Northwind Robotics - Employee Handbook", [
        "Welcome to Northwind Robotics. This handbook explains how we work,",
        "what we pay for, and the rules that keep everyone safe.",
        "",
        "Remote work: every employee may work from home up to three days",
        "per week. Core collaboration hours are 10 in the morning until",
        "4 in the afternoon, and team meetings happen inside that window.",
        "",
        "Equipment: the company provides a laptop and replaces it every",
        "three years. A second monitor and a desk chair are provided on",
        "request during your first month.",
        "",
        "Referrals: if you refer a candidate who is hired and stays for",
        "six months, you receive a referral bonus of 2000 dollars.",
    ]),
    ("Expenses and Travel", [
        "Meals while traveling for work are reimbursed up to 45 dollars",
        "per day. Keep itemised receipts for every meal claim.",
        "",
        "Hotels are reimbursed up to 180 dollars per night. Bookings",
        "above that limit need written approval from your manager before",
        "you travel.",
        "",
        "Driving your own car for work is paid at 65 cents per mile.",
        "Log every trip in the expense app on the same day you drive.",
        "",
        "Submit every expense claim within 30 days of the purchase.",
        "Any single purchase over 500 dollars needs manager approval",
        "in advance, no exceptions.",
    ]),
    ("Time Off", [
        "Full-time employees receive 20 vacation days per year, plus",
        "public holidays. Vacation is booked in the HR system at least",
        "two weeks in advance where possible.",
        "",
        "You also receive 10 paid sick days per year. Tell your manager",
        "before 9 in the morning on any day you are too ill to work.",
        "",
        "Parental leave is 16 weeks at full pay for the primary parent,",
        "and 6 weeks at full pay for the secondary parent.",
        "",
        "At most 5 unused vacation days can be carried into the next",
        "year. Anything above that expires on the first of January.",
    ]),
    ("Security Rules", [
        "Every account password must be at least 16 characters long and",
        "unique to that account. Use the company password manager.",
        "",
        "Multi-factor authentication is required on email, code hosting,",
        "and every cloud console. There are no exceptions to this rule.",
        "",
        "If you receive a suspicious email, report it to the security",
        "team within one hour and do not click any links inside it.",
        "",
        "Always use the company VPN on public wifi, and lock your screen",
        "every time you step away from your desk, even at home.",
    ]),
]


def main():
    pdf = canvas.Canvas("handbook.pdf", pagesize=A4)
    for title, lines in PAGES:
        pdf.setFont("Helvetica-Bold", 20)
        pdf.drawString(20 * mm, 272 * mm, title)
        pdf.setFont("Helvetica", 12.5)
        y = 252 * mm
        for line in lines:
            pdf.drawString(20 * mm, y, line)
            y -= 8.5 * mm
        pdf.showPage()
    pdf.save()
    print("Wrote handbook.pdf with", len(PAGES), "pages")


if __name__ == "__main__":
    main()
