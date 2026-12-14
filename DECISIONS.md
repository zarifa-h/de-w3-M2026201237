# Modelləşdirmə qərarları

1. **Satış əməliyyatı.** Hər biletə ayrıca sətir ayırmaq eyni əməliyyatı bir neçə dəfə sayardı. COUNT(*) əməliyyatları, SUM(quantity) biletləri sayır.
2. **Surroqat açar.** person_id tarixçədə təkrarlanır. Təkcə bu açarla birləşdirmə gəliri çoxalda bilər. person_sk hər versiyanı ayrıca göstərir və tam yenidən yükləmə zamanı təyin olunur.
3. **SCD 2.** SCD 1 köhnə filialı itirir. Başlanğıc tarixini daxil, son tarixi istisna etdik. Eyni gündə son CSV qeydi üstün tutulur. Plan və filial dəyişməzsə yeni versiya yaranmır. 800 ilkin sətrə 40 faktiki dəyişiklik əlavə olundu.
4. **Filial.** Satış və üzvlük filialları müstəqildir. Aylıq fəaliyyət üçün hadisənin filialı, üzvlük müqayisəsi üçün şəxsin filialı seçildi. Yasamalın cari portfelində gəlir tarixi portfeldən 4 939,52 çoxdur.
5. **Reytinq.** Populyarlığı gəlirlə ölçdük. DENSE_RANK bərabər gəlirə eyni yer verir. RANK növbəti yeri atlaya bilər. Üç fərqli gəlir səviyyəsində üçdən çox film ola bilər.
