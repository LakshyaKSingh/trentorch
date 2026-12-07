select category, max(price) as max_price, min(price) as min_price from products group by category
