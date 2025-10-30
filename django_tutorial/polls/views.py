from rest_framework.viewsets import ModelViewSet
from rest_framework.filters import SearchFilter, OrderingFilter
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import Question, Answer
from .serializers import QuestionSerializer, AnswerSerializer
from rest_framework.authentication import TokenAuthentication
from rest_framework.permissions import IsAuthenticated
from .serializers import QuestionSerializer, AnswerSerializer, QuestionPreviewSerializer
from .permissions import QuestionPermission, CanAnswerQuestion

class QuestionViewSet(ModelViewSet):
    queryset = Question.objects.all()
    serializer_class = QuestionSerializer
    http_method_names = ["get", "delete", "post", "patch"]
    permission_classes = [QuestionPermission]

    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    search_fields = ["question_text", "choices__choice_text"]
    ordering_fields = ["pub_date"]
    filterset_fields = {
        "id": ["in"],
        "question_text": ["exact", "contains"],
        "pub_date": ["gte", "lte"]
    }
    authentication_classes=[TokenAuthentication]
    permission_classes=[IsAuthenticated]

    @action(detail=True, methods=['post'], url_path="answer", url_name="answer-question", serializer_class=AnswerSerializer,permission_classes=[CanAnswerQuestion])
    def answer_question(self, request, pk=None):
        answer_serializer = self.get_serializer(data=request.data)
        answer_serializer.is_valid(raise_exception=True)
        answer_data = answer_serializer.data
        question = self.get_object()
        Answer.objects.create(
            choice_id=answer_data["choice"], question=question, user=request.user)
        question_serializer = QuestionSerializer(question, context=self.get_serializer_context())
        return Response(question_serializer.data, status=201)
    @action(detail=False,url_path="preview",url_name="questions-preview", permission_classes=[], serializer_class=QuestionPreviewSerializer)
    def question_preview(self, request):
        1/0 #вызовет исключение и приведет к ошибке
        questions=self.get_queryset()
        serializer = self.get_serializer(questions,many=True)
        return Response(serializer.data)
