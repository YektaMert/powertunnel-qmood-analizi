#!/bin/bash
# PowerTunnel-Android Sürüm Çekme ve CK Statik Analiz Boru Hattı
# Yazar: Yekta Mert YETKİN

REPO_URL="https://github.com/krlvm/PowerTunnel-Android.git"
VERSIONS=("v2.1" "v2.2" "v2.3" "v2.3.1" "v2.4" "v2.5" "v2.6" "v2.6.1" "v2.6.2" "v2.6.3")
CK_JAR_PATH="./ck-0.7.1-SNAPSHOT-jar-with-dependencies.jar"
OUTPUT_DIR="./qmood_metrics"

mkdir -p $OUTPUT_DIR
git clone $REPO_URL project_repo
cd project_repo

for version in "${VERSIONS[@]}"; do
    echo "==== Sürüm analiz ediliyor: $version ===="
    git checkout tags/$version -b branch-$version
    
    # CK Tool'un çalıştırılması
    java -jar ../$CK_JAR_PATH ./app/src/main/java true 0 False
    
    # Çıktıların ilgili sürüm klasörüne taşınması
    mkdir -p ../$OUTPUT_DIR/$version
    mv class.csv ../$OUTPUT_DIR/$version/class_metrics.csv
    mv method.csv ../$OUTPUT_DIR/$version/method_metrics.csv
done

echo "Tüm sürümlerin statik analizi tamamlandı ve CSV dosyaları üretildi."