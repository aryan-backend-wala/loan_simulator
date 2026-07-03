import calendar
import matplotlib.pyplot as plt
import numpy as np

def monthlyInterest(principal, days, rate):
    interest = principal * rate * days / 365
    return round(interest, 2)


def daysPresentInMonth(year):
    months = []
    for month in range(1, 13):
        days = calendar.monthrange(year, month)[1]
        months.append(days)
    return months


def giveMeNamesOfMonths():
    months = list(calendar.month_abbr)
    months.pop(0)
    return months


def monthInfo(
    month, open_bal, interest, principal_paid, close_bal, total_principal_paid
):
    return {
        "Month": month,
        "Opening balance": open_bal,
        "Interest": round(interest, 2),
        "Principal paid": principal_paid,
        "Closing balance": close_bal,
        "Total Principal Paid": total_principal_paid,
    }


def yearlySchedule(principal, principal_payment, rate, total_principal_paid, times):
    monthly_days = daysPresentInMonth(2026)
    namesOfMonth = giveMeNamesOfMonths()
    total_principal = total_principal_paid
    arr = []
    for i in range(len(namesOfMonth)):
        if principal == 0:
            break
        principal_paid = 0
        open_bal = principal
        if (i + 1) % times == 0:
            principal -= principal_payment
            principal_paid = principal_payment
            total_principal += principal_paid

        interest = monthlyInterest(principal, monthly_days[i], rate)
        arr.append(
            monthInfo(
                namesOfMonth[i],
                open_bal,
                interest,
                principal_paid,
                principal,
                total_principal,
            )
        )
    return arr, principal, principal_payment, total_principal


principal = 720000
rate = 7.05 / 100
principal_payment = principal / 16
times = 4

yearly, principal, principal_payment, total_principal = yearlySchedule(
    principal, principal_payment, rate, 0, times
)

# print(yearly)


def simulate_overdraft(rate, principal, numberOfPaymentsInAYear):
    times, years = numberOfPaymentsInAYear.values()
    principal_payment = principal / (times * years)
    result = []
    factor = 12 / times
    total_principal = 0
    while principal > 0:
        res, principal, principal_payment, total_principal = yearlySchedule(
            principal, principal_payment, rate, total_principal, factor
        )
        result.extend(res)

    return result


numberOfPaymentsInAYear = {"times": 4, "years": 4}

loan_1 = {"principal": 720000, "rate": 0.07}
loan_2 = {"principal": 700000, "rate": 0.0705}
loan_3 = {"principal": 405000, "rate": 0.07}

ScheduleA = simulate_overdraft(
    loan_1["rate"], loan_1["principal"], numberOfPaymentsInAYear
)
ScheduleB = simulate_overdraft(
    loan_2["rate"], loan_2["principal"], numberOfPaymentsInAYear
)
ScheduleC = simulate_overdraft(
    loan_3["rate"], loan_3["principal"], numberOfPaymentsInAYear
)

# print(ScheduleA)


def combineSchedules(loanA, loanB, loanC):
    length = len(loanA)
    arrOfCombineMonth = []
    for i in range(length):
        combineMonth = {}
        monthA, monthB, monthC = loanA[i], loanB[i], loanC[i]
        combineMonth["Month"] = monthA["Month"]
        combineMonth["Interest"] = round(
            monthA["Interest"] + monthB["Interest"] + monthC["Interest"], 2
        )
        combineMonth["Principal"] = (
            monthA["Principal paid"]
            + monthB["Principal paid"]
            + monthC["Principal paid"]
        )
        combineMonth["Total"] = combineMonth["Interest"] + combineMonth["Principal"]
        arrOfCombineMonth.append(combineMonth)
    return arrOfCombineMonth


combineData = combineSchedules(ScheduleA, ScheduleB, ScheduleC)


def totalSummaries(combineData):
    total_expense = 0
    total_interest = 0
    total_principal = 0
    for monthlyExpense in combineData:
        total_interest += monthlyExpense["Interest"]
        total_principal += monthlyExpense["Principal"]
        total_expense += monthlyExpense["Total"]
    return {
        "Total Interest": round(total_interest, 2),
        "Total Principal": round(total_principal, 2),
        "Total": round(total_expense, 2),
    }


def yearSummaries(combineData, months):
    year = 2026
    yearWiseExpense = []
    total_yearly_expense = 0
    yearWiseTotalInterest = 0
    yearWiseTotalPrincipal = 0
    for i in range(len(combineData)):
        index = (i + 1) % months
        yearWiseTotalInterest += combineData[i]["Interest"]
        yearWiseTotalPrincipal += combineData[i]["Principal"]
        total_yearly_expense += combineData[i]["Total"]
        if index == 0:
            yearlyExpense = {}
            yearlyExpense["year"] = year
            yearlyExpense["Total Interest"] = round(yearWiseTotalInterest, 2)
            yearlyExpense["Total Principal"] = round(yearWiseTotalPrincipal)
            yearlyExpense["Total Expense"] = round(total_yearly_expense, 2)
            yearWiseExpense.append(yearlyExpense)
            total_yearly_expense = 0
            yearWiseTotalInterest = 0
            yearWiseTotalPrincipal = 0
            year += 1
    return yearWiseExpense


absTotal = totalSummaries(combineData)
yearWiseTotal = yearSummaries(combineData, 12)

# print(absTotal)
# print(yearWiseTotal)

months = []
interest = []
for x in ScheduleA:
    months.append(x['Month'])
    interest.append(round(x['Interest']))
print(len(months), len(interest))
x_len = list(range(0, len(months)))
fig, ax = plt.subplots(figsize=(15,5))
ax.plot(x_len, interest)
ax.grid(True)
ax.set_xticks(x_len)
ax.set_xticklabels(months, rotation=45, fontsize=8)
ax.set_ylim(min(interest), 4500)
ax.grid(True, linestyle='--', alpha=0.5)
plt.show()



