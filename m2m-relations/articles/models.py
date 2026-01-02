from django.db import models


class Section(models.Model):
    name = models.CharField(max_length=200, verbose_name="Название раздела")

    def str(self):
        return self.name

    class Meta:
        verbose_name = "Раздел"
        verbose_name_plural = "Разделы"
        ordering = ['name']


class Article(models.Model):
    title = models.CharField(max_length=200, verbose_name="Заголовок")
    text = models.TextField(verbose_name="Текст")
    published_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата публикации")

    image = models.ImageField(
        upload_to='articles/',
        verbose_name="Изображение",
        blank=True,
        null=True
    )

    sections = models.ManyToManyField(
        Section,
        through='ArticleSection',
        verbose_name="Разделы"
    )

    def str(self):
        return self.title

    class Meta:
        verbose_name = "Статья"
        verbose_name_plural = "Статьи"
        ordering = ['-published_at']


class ArticleSection(models.Model):
    article = models.ForeignKey(Article, on_delete=models.CASCADE, verbose_name="Статья")
    section = models.ForeignKey(Section, on_delete=models.CASCADE, verbose_name="Раздел")
    is_main = models.BooleanField(default=False, verbose_name="Основной раздел")

    class Meta:
        verbose_name = "Раздел статьи"
        verbose_name_plural = "Разделы статей"
        unique_together = [['article', 'section']]

    def str(self):
        return f"{self.article.title} - {self.section.name}"
