# C2 Lab Scope

Havoc ve Sliver burada yalnızca mimari ve tespit perspektifinden ele alınır. Implant üretimi, persistence, lateral movement, uzaktan komut çalıştırma ve gerçek beacon dağıtımı kapsam dışıdır.

## Mock beacon yaşam döngüsü

`staged -> check-in -> idle -> alert -> contain -> remove` durumları, gerçek bağlantı kurmadan JSON test olayları olarak SIEM pipeline'ına verilebilir. Her olayda `lab=true`, `operator`, `correlation_id`, kaynak süreç ve hedef hostname alanları bulunmalıdır.

Blue Team; Sysmon Process Creation, Network Connection, DNS sorguları, periyodik aralıklar, User-Agent/SNI ve süreç-ağaç ilişkisini birlikte değerlendirmelidir. Tek bir imza yerine davranışsal korelasyon ve allowlist kullanılmalıdır.
