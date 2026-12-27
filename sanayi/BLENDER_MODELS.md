# Blender model aktarımı

Bu klasör, SANAYİ SİMULATOR için Blender'dan dışa aktarılan GLB modellerini barındırır.

## Desteklenen modeller

- `assets/models/car.glb` — oyuncu araçları için araç modeli.
- `assets/models/character.glb` — yaya karakter modeli.

Model dosyaları mevcut değilse oyun mevcut prosedürel 3D modellerle çalışmaya devam eder. Dosyaları eklediğinde sayfa yenilendiğinde GLB modeller otomatik yüklenir.

## Blender dışa aktarma ayarları

1. Modeli gerçek dünya ölçülerinde, metre birimiyle hazırla.
2. Objeyi mümkün olduğunca orijine yakın tut; araçta ön taraf Blender'da -Y yönü, karakterde yukarı yön Z olabilir. GLTF dışa aktarma eksen dönüşümünü uygular.
3. Gereksiz kamera ve ışıkları kaldır; mesh'lerde normal yönlerini kontrol et.
4. `File → Export → glTF 2.0` menüsünü aç.
5. Format olarak **GLB** seç; **Apply Modifiers** ve **+Y Up** ayarlarını açık bırak.
6. Dokuları **Embed** seçeneğiyle dosyanın içine göm.
7. Araç için `car.glb`, karakter için `character.glb` adını kullan ve dosyaları bu klasöre koy.

## Ölçek ve gölgeler

Oyun yüklenen modeli otomatik olarak sınır kutusuna göre ölçeklendirir, zemine oturtur ve mesh gölgelerini açar. Araç modelinin en uzun boyutu yaklaşık 4,2 oyun birimine, karakterin en uzun boyutu 2,2 oyun birimine ayarlanır.
