-- En cox deyisikliyi olan uzvun butun versiyalari
SELECT member_key, person_id, name, branch, plan, valid_from, valid_to, is_current
FROM dim_member
WHERE person_id = (
    SELECT person_id
    FROM dim_member
    GROUP BY person_id
    ORDER BY COUNT(*) DESC, person_id
    LIMIT 1
)
ORDER BY valid_from
