# Active Directory Lab Scope

Bu belge yalnızca izole, snapshot alınmış bir AD eğitim ortamı içindir. Kerberoasting, AS-REP Roasting ve DCSync kavramlarının amacı; hangi önkoşulların ve logların inceleneceğini öğretmektir. Gerçek domain, gerçek kullanıcı parolası veya üretim hesabı kullanılmaz.

## Kontrollü çalışma akışı

1. Yazılı kapsam ve geri dönüş planını onaylayın; yalnızca düşük ayrıcalıklı test hesabı kullanın.
2. SPN, pre-authentication ve replikasyon yetkisi yapılandırmalarını envanterleyin.
3. Windows Security, Directory Service ve Sysmon telemetrilerini toplamayı doğrulayın.
4. Saldırı komutlarını çalıştırmak yerine lab eğitmeni tarafından üretilen mock olayları Sigma kuralına gönderin.
5. Test hesabını, token'ları ve snapshot'ı geri alın; kanıtları güvenli biçimde imha edin.

## Beklenen gözlem noktaları

Process Creation, şüpheli LDAP sorgu örüntüleri, yüksek hacimli service-ticket istekleri, replikasyon çağrıları ve olağandışı kaynak bilgisayarlar ilişkilendirilmelidir. `blueteam/sigma_rules/ad_c2_detection.yaml` başlangıç tespitidir; tek başına kesin karar mekanizması değildir.
