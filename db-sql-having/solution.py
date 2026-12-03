select user_id,count(user_id) as order_count from orders group by  user_id having order_count>1
