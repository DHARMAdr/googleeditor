plugins {
    id("com.android.application")
}

android {
    namespace = "com.dharmadr.googleeditor"
    compileSdk = 35

    defaultConfig {
        applicationId = "com.dharmadr.googleeditor"
        minSdk = 24
        targetSdk = 35
        versionCode = 1
        versionName = (project.findProperty("appVersion") as String?) ?: "1.0.0"
    }

    buildTypes {
        release {
            isMinifyEnabled = false
            // Signed with debug config in CI so users can install the APK directly without Play Store keys
            signingConfig = signingConfigs.getByName("debug")
        }
        debug {
            isMinifyEnabled = false
        }
    }

    compileOptions {
        sourceCompatibility = JavaVersion.VERSION_17
        targetCompatibility = JavaVersion.VERSION_17
    }
}

dependencies {
    implementation(platform("org.jetbrains.kotlin:kotlin-bom:1.8.22"))
    implementation("androidx.appcompat:appcompat:1.7.0")
    implementation("androidx.core:core:1.15.0")
    implementation("androidx.webkit:webkit:1.12.1")
}
