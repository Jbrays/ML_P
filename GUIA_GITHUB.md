# 📤 Guía para subir a GitHub

## Pasos para crear y subir el repositorio

### 1. Crear repositorio en GitHub

1. Ve a [github.com](https://github.com) e inicia sesión
2. Haz clic en el botón **"+"** en la esquina superior derecha
3. Selecciona **"New repository"**
4. Configura tu repositorio:
   - **Repository name**: `detector-somnolencia` (o el nombre que prefieras)
   - **Description**: Sistema de detección de somnolencia con TensorFlow y OpenCV
   - **Public** o **Private** (tu elección)
   - ⚠️ **NO** marques "Initialize this repository with a README"
5. Haz clic en **"Create repository"**

### 2. Conectar repositorio local con GitHub

Copia y ejecuta estos comandos en tu terminal (reemplaza `TU-USUARIO` con tu nombre de usuario de GitHub):

```bash
cd /home/jeff/Documentos/P_ml

# Añadir el remote
git remote add origin https://github.com/TU-USUARIO/detector-somnolencia.git

# Renombrar rama a main (opcional, GitHub usa 'main' ahora)
git branch -M main

# Subir el código
git push -u origin main
```

### 3. Actualizar información personal en README

Antes de hacer público, edita `README.md` y actualiza:
- Tu nombre
- Tu usuario de GitHub
- Cualquier otra información personal

### 4. Comandos útiles para futuras actualizaciones

```bash
# Ver estado
git status

# Agregar cambios
git add .

# Hacer commit
git commit -m "Descripción de los cambios"

# Subir cambios
git push
```

## 🔐 Autenticación

Si GitHub te pide credenciales, tienes dos opciones:

### Opción 1: HTTPS con Personal Access Token
1. Ve a GitHub → Settings → Developer settings → Personal access tokens → Tokens (classic)
2. Genera un nuevo token con permisos de "repo"
3. Usa el token como contraseña cuando git te lo pida

### Opción 2: SSH (recomendado)
```bash
# Generar clave SSH
ssh-keygen -t ed25519 -C "tu-email@example.com"

# Copiar clave pública
cat ~/.ssh/id_ed25519.pub

# Añadir en GitHub → Settings → SSH and GPG keys → New SSH key

# Cambiar remote a SSH
git remote set-url origin git@github.com:TU-USUARIO/detector-somnolencia.git
```

## ✅ Verificar

Una vez subido, verifica que todo esté en:
`https://github.com/TU-USUARIO/detector-somnolencia`

¡Listo! Tu proyecto ya está en GitHub 🎉
