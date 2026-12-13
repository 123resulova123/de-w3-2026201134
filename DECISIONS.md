# Qərar jurnalı

| Qərar | Seçdiyim | Rədd etdiyim alternativ | Səbəb |
|---|---|---|---|
| Dənəvərlik | 1 sətir = 1 ziyarət qeydi | Gün və filial üzrə cəmlənmiş sətir | Cəmləsəm üzv və məşq üzrə təhlil itərdi |
| Açar | Surroqat member_key | person_id-ni açar etmək | SCD 2-də bir üzvün bir neçə versiyası olur |
| SCD tipi | Tip 2 | Tip 1 (üzərinə yazmaq) | Keçmiş gəlir köhnə filialda qalmalıdır |
| Top-3 funksiyası | RANK | DENSE_RANK | Bərabərlikdən sonra yer atlanır, siyahı daha qısa olur |
| Baza | DuckDB | PostgreSQL | Ayrıca server tələb etmir |
