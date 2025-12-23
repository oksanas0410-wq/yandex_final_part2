Задание 1
SELECT c.login, Count(o.id) AS "deliveryCount" 
FROM "Couriers" AS c LEFT JOIN "Orders" AS o ON c.id = o."courierId" WHERE o."inDelivery" = true GROUP BY c.login;
# используется LEFT JOIN так как нужно получить список логинов курьеров

Задание 2
SELECT track, 
     CASE 
        WHEN finished = true 
        THEN 2 WHEN cancelled = true 
        THEN -1 WHEN "inDelivery" = true 
        THEN 1 
        ELSE 0 END AS status 
FROM "Orders";

