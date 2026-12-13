select name,score, dense_Rank() over (order by score desc) as score_rank from scores
