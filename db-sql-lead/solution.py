SELECT user_id,event,lead(event) over (partition by user_id order by ts) as next_event from events
