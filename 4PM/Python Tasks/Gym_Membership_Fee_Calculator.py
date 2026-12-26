Customer_name = "aarohi"
Membership_plan_name = "Gold"
Monthly_membership_fee = 1500
Number_of_months = 4
Personal_training_fee_per_month = 1000
Discount_percentage = 15
total_membership_fee = Monthly_membership_fee * Number_of_months
total_personal_training_charges =Personal_training_fee_per_month * Number_of_months
subtotal = total_membership_fee + total_personal_training_charges
discount_amount = subtotal * Discount_percentage/100
GST = discount_amount * 18/100
final_amount = discount_amount + GST
print(f'''
Customer name :{Customer_name}
Membership plan name :{Membership_plan_name}
Monthly membership fee :{Monthly_membership_fee}
Number of months :{Number_of_months}
Personal training fee per month :{Personal_training_fee_per_month}
Discount percentage :{Discount_percentage}
total membership fee :{total_membership_fee}
total personal training charges :{total_personal_training_charges}
subtotal :{subtotal}
discount amount :{discount_amount}
GST :{GST}
final payable amount :{final_amount}''')