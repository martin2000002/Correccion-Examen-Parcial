FROM {{ source('megaline', 'megaline_users') }} AS u

INNER JOIN {{ source('megaline', 'megaline_plans') }} AS p
    ON u.plan = p.plan_name

LEFT JOIN {{ ref('stg_calls') }} AS c
    ON u.user_id = c.user_id

LEFT JOIN {{ ref('stg_messages') }} AS m
    ON u.user_id = m.user_id

LEFT JOIN {{ ref('stg_internet') }} AS i
    ON u.user_id = i.user_id