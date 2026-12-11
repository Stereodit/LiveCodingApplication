# LiveCoding Application

Стартовый проект для практической части Android-собеседования. В проекте подключены Kotlin, Jetpack Compose, AndroidX Lifecycle, Coroutines, Retrofit, Gson и Koin.

## Запуск

1. Откройте корень проекта в Android Studio. Для Gradle используйте JDK 25. Подойдёт встроенный JDK 25 в Android Studio. Установите Android SDK 37.
2. Выполните Gradle Sync и запустите конфигурацию `app` на эмуляторе API 26 или новее. Должен открыться пустой экран.
3. Для проверки сборки из терминала выполните `./gradlew :app:assembleDebug` (Windows — `gradlew.bat :app:assembleDebug`).

## Задание

Время на практику — 40 минут. Сделайте экран «Цитаты» с кнопкой **«Загрузить»**. По нажатию загрузите список через Retrofit и покажите текст и автора для первых 10 цитат. Во время запроса покажите индикатор загрузки. Если запрос завершился ошибкой, покажите сообщение и дайте повторить попытку.

Если останется время, устно объясните, как сохранять последний успешный список и показывать его при следующем запуске без сети.

## DI

Koin уже запускается из `QuotesApplication`. В [QuotesModule.kt](app/src/main/java/aston/livecoding/di/QuotesModule.kt) зарегистрирован `Retrofit` с адресом DummyJSON и Gson.

Добавляйте зависимости фичи в этот модуль. Чтобы получить Retrofit при регистрации API, используйте `get<Retrofit>()`. Репозиторий можно зарегистрировать через `singleOf`, а ViewModel через `viewModelOf` и получить в Compose вызовом `koinViewModel()`.

## API

Во всех сборках используйте [DummyJSON Quotes API](https://dummyjson.com/docs/quotes). Запрос — `GET https://dummyjson.com/quotes?limit=10`. Массив находится в поле `quotes`; у каждой цитаты есть `id`, `quote` и `author`. Пример:

```json
{
  "quotes": [
    { "id": 1, "quote": "Пример текста цитаты", "author": "Имя автора" }
  ]
}
```

Для проверки обработки ошибки отключите интернет в эмуляторе и повторите запрос.
