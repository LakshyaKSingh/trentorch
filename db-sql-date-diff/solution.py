SELECT name,
  cast(strftime('%Y','2024-06-30') as INTEGER)-CAST(strftime('%Y',birth_date)as INTEGER)- (strftime('%m-%d','2024-06-30') < strftime('%m-%d',birth_date)) as age_years, cast(julianday('2024-06-30') - julianday(registered_on) as INTEGER) as days_registered from users
