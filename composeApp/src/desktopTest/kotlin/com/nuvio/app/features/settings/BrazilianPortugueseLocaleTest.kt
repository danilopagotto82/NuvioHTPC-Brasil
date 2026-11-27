package com.nuvio.app.features.settings

import java.util.Locale
import kotlinx.coroutines.runBlocking
import nuvio.composeapp.generated.resources.Res
import nuvio.composeapp.generated.resources.action_save
import nuvio.composeapp.generated.resources.action_enter_fullscreen
import nuvio.composeapp.generated.resources.compose_settings_page_debrid
import org.jetbrains.compose.resources.getString
import kotlin.test.AfterTest
import kotlin.test.Test
import kotlin.test.assertEquals

class BrazilianPortugueseLocaleTest {
    private val original = Locale.getDefault()

    @AfterTest
    fun restoreLocale() = Locale.setDefault(original)

    @Test
    fun distinguishesBrazilianAndEuropeanPortuguese() {
        assertEquals(AppLanguage.PORTUGUESE_BRAZIL, AppLanguage.fromCode("pt-BR"))
        assertEquals(AppLanguage.PORTUGUESE_BRAZIL, AppLanguage.fromCode("pt-br"))
        assertEquals(AppLanguage.PORTUGUESE, AppLanguage.fromCode("pt"))
        assertEquals(AppLanguage.ENGLISH, AppLanguage.fromCode(null))
    }

    @Test
    fun resolvesBrazilianPortugueseResources() = runBlocking {
        Locale.setDefault(Locale.forLanguageTag(AppLanguage.PORTUGUESE_BRAZIL.code))
        assertEquals("Salvar", getString(Res.string.action_save))
        assertEquals("Entrar em tela cheia", getString(Res.string.action_enter_fullscreen))
        assertEquals("Serviços Debrid", getString(Res.string.compose_settings_page_debrid))
    }

    @Test
    fun preservesOriginalPortugueseAndEnglish() = runBlocking {
        Locale.setDefault(Locale.forLanguageTag(AppLanguage.PORTUGUESE.code))
        assertEquals("Guardar", getString(Res.string.action_save))
        Locale.setDefault(Locale.ENGLISH)
        assertEquals("Save", getString(Res.string.action_save))
    }
}
