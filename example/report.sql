-- Compare completion rates across content.
SELECT title,ROUND(100.0*completions/NULLIF(starts,0),1) AS completion_pct
FROM observations
ORDER BY completion_pct DESC;
