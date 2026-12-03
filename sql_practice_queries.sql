-- SELECT current_database();


-- SELECT * FROM  materials;

-- SELECT * FROM  materials WHERE stock_quantity >= 1000;

-- SELECT * FROM  materials WHERE unit_price > 200;

-- SELECT * FROM  materials WHERE stock_quantity >= 500;


-- SELECT * FROM  materials WHERE category <>'Building';

-- -- and OPERATOR

-- SELECT * FROM materials WHERE stock_quantity >= 500 AND unit_price < 200;

-- -- or operator

-- SELECT * FROM materials WHERE category = 'Building' OR category = 'Metal';


-- -- ORDER BY

-- SELECT * FROM materials ORDER BY unit_price DESC;

-- -- LIMIT
-- -- SELECT *
-- -- FROM materials 
-- -- ORDER BY unit_price DESC
-- -- LIMIT 5;


-- SELECT *
-- FROM materials
-- WHERE stock_quantity > 500;

-- SELECT *
-- FROM materials
-- WHERE unit_price < 300;

-- SELECT *
-- FROM materials
-- WHERE stock_quantity BETWEEN 100 AND 500;

-- SELECT *
-- FROM materials
-- ORDER BY stock_quantity DESC;

-- SELECT *
-- FROM materials
-- ORDER BY unit_price ASC
-- LIMIT 2;


-- SELECT *
-- FROM materials
-- LIMIT 10;

WITH materials_demo AS (
    SELECT *
    FROM (VALUES
        (1, 'Cement'),
        (2, 'Steel'),
        (3, 'Sand'),
        (4, 'Bricks')
        
    ) AS m(material_id, material_name)
),
suppliers_demo AS (
    SELECT *
    FROM (VALUES
        (1, 'ABC Suppliers'),
        (2, 'XYZ Traders'),
        (4, 'PQR Suppliers')
    ) AS s(material_id, supplier_name)
)
SELECT
    m.material_id,
    m.material_name,
    s.supplier_name
FROM materials_demo AS m
LEFT JOIN suppliers_demo AS s
    ON m.material_id = s.material_id;


WITH materials_demo AS (
    SELECT *
    FROM (VALUES
        (1, 'Cement'),
        (2, 'Steel'),
        (3, 'Sand'),
        (4, 'Bricks')
    ) AS m(material_id, material_name)
),
suppliers_demo AS (
    SELECT *
    FROM (VALUES
        (1, 'ABC Suppliers'),
        (2, 'XYZ Traders'),
        (4, 'PQR Suppliers')
    ) AS s(material_id, supplier_name)
)
SELECT
    m.material_id,
    m.material_name
FROM materials_demo AS m
LEFT JOIN suppliers_demo AS s
    ON m.material_id = s.material_id
WHERE s.supplier_name IS NULL;