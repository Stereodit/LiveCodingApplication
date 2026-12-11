package aston.livecoding

import androidx.test.platform.app.InstrumentationRegistry
import androidx.test.ext.junit.runners.AndroidJUnit4

import org.junit.Test
import org.junit.runner.RunWith

import org.junit.Assert.assertEquals
import org.koin.core.context.GlobalContext
import retrofit2.Retrofit

/**
 * Instrumented test, which will execute on an Android device.
 *
 * See [testing documentation](http://d.android.com/tools/testing).
 */
@RunWith(AndroidJUnit4::class)
class ExampleInstrumentedTest {
    @Test
    fun useAppContext() {
        // Context of the app under test.
        val appContext = InstrumentationRegistry.getInstrumentation().targetContext
        assertEquals("aston.livecoding", appContext.packageName)
    }

    @Test
    fun koinProvidesConfiguredRetrofit() {
        val retrofit = GlobalContext.get().get<Retrofit>()

        assertEquals("https://dummyjson.com/", retrofit.baseUrl().toString())
    }
}
