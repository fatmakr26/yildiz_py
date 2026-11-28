# yildiz_py - Kaplumbağayla Yıldız Çizme

Bu ROS 2 Humble paketi, `turtlesim` simülasyonunda kaplumbağayı başlangıç konumuna getirir, `/clear` servisi ile ekranı temizler ve `kenar` parametresi (varsayılan `4.0`) kullanarak 5 köşeli düzgün bir yıldız çizer.

## Paket İçeriği

* `yildiz_py/yildiz_ciz.py`: Başlangıç konumuna gitme, ekranı temizleme ve parametrik yıldız çizimi yapan ROS 2 düğümü
* `yildiz.png`: Turtlesim çizim çıktısı ekran görüntüsü

## Derleme ve Kurulum

```bash
cd ~/ros2_ws
colcon build 
source install/setup.bash
