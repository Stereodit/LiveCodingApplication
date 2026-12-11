package aston.livecoding

import android.app.Application
import aston.livecoding.di.quotesModule
import org.koin.android.ext.koin.androidContext
import org.koin.core.context.startKoin

class QuotesApplication : Application() {
    override fun onCreate() {
        super.onCreate()
        startKoin {
            androidContext(this@QuotesApplication)
            modules(quotesModule)
        }
    }
}
