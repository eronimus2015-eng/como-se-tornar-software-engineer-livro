-- filtrar e ordenar
SELECT dia, minutos FROM sessao
WHERE minutos >= 30 ORDER BY dia DESC LIMIT 10;

-- juntar tabelas e agregar
SELECT a.nome, SUM(s.minutos) AS total
FROM sessao s
JOIN assunto a ON a.id = s.assunto_id
GROUP BY a.nome
HAVING SUM(s.minutos) > 60
ORDER BY total DESC;

-- incluir quem não tem nenhuma sessão
SELECT a.nome, COALESCE(SUM(s.minutos), 0) AS total
FROM assunto a
LEFT JOIN sessao s ON s.assunto_id = a.id
GROUP BY a.nome;
