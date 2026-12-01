#pragma once

#include "CoreMinimal.h"
#include "Subsystems/WorldSubsystem.h"
#include "PFTRoutes.generated.h"

class ACharacter;
class ULineBatchComponent;
class UTexture2D;
class UTextRenderComponent;

UCLASS()
class PFTNAVIGATOR_API UPFTRoutes : public UTickableWorldSubsystem
{
    GENERATED_BODY()

public:
    bool DoesSupportWorldType(EWorldType::Type WorldType) const override;
    void OnWorldBeginPlay(UWorld& World) override;
    bool IsTickable() const override;
    void Tick(float DeltaTime) override;
    TStatId GetStatId() const override;
    void Deinitialize() override;

#if WITH_DEV_AUTOMATION_TESTS
    uint32 GetTrailDrawCountForTests() const { return TrailDrawCount; }
#endif

    bool HasDestination(const FString& RoomId) const { return Destinations.Contains(RoomId); }
    bool Preview(const ACharacter& Character, const FString& RoomId, TArray<FVector>& Points, FString& Estimate) const;
    bool Start(ACharacter& Character, const FString& RoomId, const FString& RoomName);
    void Stop();
#if WITH_DEV_AUTOMATION_TESTS
    uint32 GetPathBuildCountForTests() const { return PathBuildCount; }
#endif

    bool IsGuiding() const { return Walker.IsValid(); }
    bool HasArrived() const { return bArrived; }
    bool CanRetry() const { return bCanRetry; }
    bool IsReplanning() const { return bReplanning; }
    void SetReducedMotion(bool bEnabled) { bReducedMotion = bEnabled; }
    FVector NextPoint() const { return Path.IsValidIndex(NextIndex) ? Path[NextIndex] : FVector::ZeroVector; }
    const FText& GetMessage() const { return Message; }
    uint32 GetPlanRevision() const { return PlanRevision; }
    TArrayView<const FVector> GetRemainingPath() const;
    FText DescribeSteps(const FVector& Position, TArrayView<const FVector> Points) const;
    FText GetRemainingSteps() const;
    const TPair<FString, FVector2D>* GetRouteLandmark(TArrayView<const FVector> Points) const;
    UTexture2D* GetFloorMap(FBox2D& Bounds);

private:
    struct FPreviewRoute
    {
        TWeakObjectPtr<const ACharacter> Character;
        FString RoomId;
        FVector Position;
        float WalkSpeed;
        TArray<FVector> Points;
    };

    struct FNode
    {
        FVector Floor;
        uint8 Links;
        int32 StepsFromBoundary = 0;
    };

    struct FRouteTarget
    {
        FIntPoint Cell = FIntPoint::ZeroValue;
        TOptional<FVector> RoomStop;
    };

    struct FStationaryTrail
    {
        FVector2D Position;
        uint32 Revision;
        int32 Waypoint;

        bool operator==(const FStationaryTrail& Other) const = default;
    };

    void LoadGraph(const FString& Map);
    void MeasureClearance();
    bool Plan(const ACharacter& Character, const FRouteTarget& Target, const FString* PreviewRoomId = nullptr);
    bool UsePreview(const ACharacter& Character, const FString& RoomId);
    bool BuildPath(const ACharacter& Character, const FRouteTarget& Target, TArray<FVector>& Points) const;
    bool CanCross(const ACharacter& Character, const FVector& Start, const FVector& End) const;
    bool CanWalkSegment(const ACharacter& Character, const FVector& Start, const FVector& End,
        double HeightTolerance, bool bCheckEnd = false) const;
    void AdvanceWaypoints(const ACharacter& Character, const FVector& Position);
    void DrawPath(const FVector& Position);
    void ShowArrival(const FVector& Position);
    void UpdateDirections(const FVector& Position, const FRotator& View, double WalkSpeed);
    void EndGuidance(const FText& NewMessage);

    TMap<FIntPoint, FNode> Nodes;
    TSet<FIntPoint> SeatingCells;
    TMap<FString, FRouteTarget> Destinations;
    TMap<FString, FVector2D> Landmarks;
    mutable TOptional<FPreviewRoute> LastPreview;
#if WITH_DEV_AUTOMATION_TESTS
    mutable uint32 PathBuildCount = 0;
#endif
    TArray<FVector> Path;
    TArray<double> PathDistances;
    TArray<int32> TurnPoints;
    TOptional<FStationaryTrail> LastStationaryTrail;
    UPROPERTY() TObjectPtr<ULineBatchComponent> Trail;
    UPROPERTY() TObjectPtr<UTextRenderComponent> ArrivalLabel;
    UPROPERTY(Transient) TObjectPtr<UTexture2D> FloorMap;
    FBox2D FloorMapBounds{ForceInit};
    TWeakObjectPtr<ACharacter> Walker;
    FString Destination;
    FRouteTarget Goal;
    FText Message;
    int32 Step = 0;
    int32 NextIndex = 0;
    uint32 PlanRevision = 0;
    double WalkwayYaw = 0.0;
    double NextTrailUpdate = 0.0;
    float UpdateTime = 0;
    bool bArrived = false;
    bool bCanRetry = false;
    bool bReplanning = false;
    bool bReducedMotion = false;
#if WITH_DEV_AUTOMATION_TESTS
    uint32 TrailDrawCount = 0;
#endif
};
