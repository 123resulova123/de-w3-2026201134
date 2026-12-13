# Həftə 3 hesabatı. ID: 2026201134, domen: fitnes klub

## Biznes prosesi və dənəvərlik
Fitnes klubun Yasamal, Nəsimi və Nərimanov filialları var. Üzvlər filiallara gəlib məşqlərdə iştirak edir. Hər ziyarətdə üzv, məşq, filial, tarix və say qeyd olunur, gəlir = say × məşqin qiyməti. Üzvlər zaman keçdikcə filial və paketlərini dəyişə bilər.

**Dənəvərlik:** fact_visit cədvəlində bir sətir bir ziyarət qeydidir (bir event_id).

## Sxem
![Ulduz sxemi](sxem.jpg)

```mermaid
erDiagram
    dim_date ||--o{ fact_visit : date_key
    dim_member ||--o{ fact_visit : member_key
    dim_workout ||--o{ fact_visit : workout_key
    dim_branch ||--o{ fact_visit : branch_key
```

## Sətir sayları
| Cədvəl | Sətir |
|---|---|
| dim_date | 332 |
| dim_branch | 3 |
| dim_workout | 300 |
| dim_member | 852 (800 üzv) |
| fact_visit | 25000 |

## SCD 2
64 dəyişiklikdən 52-si yeni versiya yaratdı, 11-ində heç nə dəyişməmişdi, 1-i eyni gündə ikinci dəyişiklik idi.
Ən çox versiyası olan üzvlərdən biri üzv_568-dir (queries/scd_versions.sql):

| Filial | Paket | valid_from | valid_to |
|---|---|---|---|
| Nərimanov | premium | 2026-01-01 | 2026-09-30 |
| Yasamal | premium | 2026-10-01 | 2026-10-31 |
| Nərimanov | standart | 2026-11-01 | 9999-12-31 |

## Sorğular
**a. Aylıq ziyarət və gəlir (CTE), 33 sətir**

| Filial | Ay | Ziyarət | Gəlir |
|---|---|---|---|
| Nərimanov | 1 | 714 | 37072.14 |
| Nərimanov | 2 | 783 | 40855.74 |
| Nərimanov | 3 | 797 | 40323.91 |

**b. Hər ayın top-3 məşqi (RANK), 61 sətir**
1-ci ayda məşq_274 birincidir (16 ziyarət), 6 məşq 14 ziyarətlə 2-ci yeri bölüşür.
RANK seçdim: bərabər nəticəlilər eyni yeri alır və sonrakı yer nömrələri atlanır, ona görə DENSE_RANK-dan daha qısa siyahı verir.

**c. Aylıq artım (LAG)**

| Filial | Ay | Gəlir | Artım % |
|---|---|---|---|
| Nərimanov | 2 | 40855.74 | 10.21 |
| Nərimanov | 3 | 40323.91 | -1.30 |
| Nərimanov | 6 | 38223.12 | -11.79 |

**d. İstifadə olunmamış məşqlər (anti-join):** 0 sətir, 300 məşqin hamısında ən azı bir ziyarət var.

**e. SCD 2 və SCD 1**

| Filial | SCD 2 | SCD 1 | Fərq |
|---|---|---|---|
| Nərimanov | 444662.53 | 444885.67 | 223.14 |
| Nəsimi | 440892.47 | 442660.25 | 1767.78 |
| Yasamal | 425760.80 | 423769.88 | -1990.92 |

Fərqlərin cəmi 0-dır: ümumi gəlir dəyişmir, filiallar arasında bölgü dəyişir. Keçmiş dövrün filial nəticəsi üçün SCD 2, üzvləri indiki filialına görə təhlil etmək üçün SCD 1 uyğundur.

**f. EXPLAIN ANALYZE:** ən yavaş sorğu b_top3. fact_visit(workout_key) indeksindən əvvəl 16.9 ms, sonra 17.5 ms. Sorğu bütün 25000 sətri oxuyur, ona görə indeks fayda vermir. Planlar: explain_analyze.txt.
İlk cəhddə indeksi member_key sütununa qoymuşdum, b_top3 bu sütundan istifadə etmədiyi üçün dəyişdim.

## SQL injection
| Funksiya | 'Yasamal' | ' OR '1'='1 |
|---|---|---|
| Sətir birləşdirmə | 259 | 852 (bütün cədvəl) |
| Parametrli | 259 | 0 |

## Sınadığım 2 alət
- QUALIFY: pəncərə funksiyasının nəticəsini alt sorğusuz filtrləməyə imkan verir.
- Mermaid erDiagram: sxemi mətn kimi Git-də saxlamaq olur.
