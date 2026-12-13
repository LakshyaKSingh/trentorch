select month,revenue, Lag(revenue) over (order by MONTH) as prev_revenue FROM monthly_sales
order by month
