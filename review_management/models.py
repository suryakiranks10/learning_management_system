from django.db import models

from django.conf import settings

from django.core.validators import MinValueValidator,MaxValueValidator

from course_management.models import Course


class Review(models.Model):

    student = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="reviews"
    )

    course = models.ForeignKey(
        Course,
        on_delete=models.CASCADE,
        related_name="reviews"
    )

    rating = models.FloatField()

    comment = models.TextField(blank=True,null=True)

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    class Meta:

        ordering = ["-created_at"]

# one student can review one course only once
        constraints = [
            models.UniqueConstraint(
                fields=["student","course"],
                name="unique_student_course_review"
            )
        ]

    def __str__(self):

        return f"{self.student} - {self.course} - {self.rating}"