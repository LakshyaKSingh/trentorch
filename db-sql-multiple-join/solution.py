select u.name as user_name,p.name as product_name,o.quantity from orders o inner join users u on o.user_id = u.id inner join products p on o.product_id = p.id
